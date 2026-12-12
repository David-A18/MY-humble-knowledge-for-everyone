"""Observe actual OTLP delivery, retry expiry and recovery in a private kind cluster."""

import argparse
import importlib.util
import json
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import urllib.error
import uuid

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sender", HERE / "send-span.py")
sender = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sender)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


class BackendPresentError(RuntimeError):
    """The backend has not been removed, so this is not yet a controlled outage."""


def run(*command, timeout=180):
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=timeout)
    require(result.returncode == 0, "Command failed: " + " ".join(command) + "\n" + result.stderr)
    return result.stdout


def wait_for(description, check, timeout=90):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = check()
        if result:
            return result
        time.sleep(1)
    raise RuntimeError("Timed out waiting for " + description)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    versions = json.loads((HERE / "lab-versions.json").read_text(encoding="utf-8"))
    report = {"checks": {}, "versions": {"python": sys.version.split()[0], "collector": versions["collector"]}}
    with tempfile.TemporaryDirectory(prefix="kb-collector-") as directory:
        temporary = Path(directory)
        cluster = temporary.name.replace("_", "-")
        kubeconfig = str(temporary / "kubeconfig")
        context = "kind-" + cluster
        report["cluster"] = cluster
        created = False
        forward = None
        forward_log = None
        backend_live = True
        backend_log_archive = []
        last_backend_uid = None

        def kube(*command):
            return run("kubectl", "--kubeconfig", kubeconfig, "--context", context, *command)

        def logs(deployment):
            return kube("logs", "-n", "telemetry-lab", "deployment/" + deployment)

        def stop_forward():
            nonlocal forward, forward_log
            if forward:
                forward.terminate()
                try:
                    forward.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    forward.kill()
                    forward.wait(timeout=10)
                forward = None
            if forward_log:
                forward_log.close()
                forward_log = None

        def start_forward():
            nonlocal forward, forward_log
            stop_forward()
            with socket.socket() as candidate:
                candidate.bind(("127.0.0.1", 0))
                port = candidate.getsockname()[1]
            forward_log = (temporary / "forward.log").open("w", encoding="utf-8")
            forward = subprocess.Popen(["kubectl", "--kubeconfig", kubeconfig, "--context", context,
                                        "port-forward", "-n", "telemetry-lab", "service/collector",
                                        f"{port}:4318", "--address=127.0.0.1"],
                                       stdout=forward_log, stderr=subprocess.STDOUT)

            def listening():
                require(forward.poll() is None, "Port-forward exited; inspect the lab diagnostics")
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=1):
                        return True
                except OSError:
                    return False

            wait_for("port-forward", listening, 30)
            return f"http://127.0.0.1:{port}/v1/traces"

        def backend_pods():
            return json.loads(kube("get", "pods", "-n", "telemetry-lab", "-l", "app=backend", "-o", "json"))["items"]

        def require_backend_absent():
            if backend_pods():
                raise BackendPresentError("Backend Pods still exist; cannot start outage assertion")

        def backend_available(available):
            nonlocal backend_live, last_backend_uid
            if not available:
                pods = backend_pods()
                require(len(pods) == 1, "Expected one backend Pod before stopping it")
                last_backend_uid = pods[0]["metadata"]["uid"]
                backend_log_archive.append(logs("backend"))
                kube("scale", "deployment/backend", "-n", "telemetry-lab", "--replicas=0")
                kube("wait", "--for=delete", "pod", "-n", "telemetry-lab", "-l", "app=backend", "--timeout=90s")
                require_backend_absent()
                backend_live = False
            else:
                kube("scale", "deployment/backend", "-n", "telemetry-lab", "--replicas=1")
                kube("rollout", "status", "deployment/backend", "-n", "telemetry-lab", "--timeout=120s")
                pods = backend_pods()
                require(len(pods) == 1 and pods[0]["metadata"]["uid"] != last_backend_uid,
                        "Backend must recover in a replacement Pod")
                report["backend_pod_uids"].append(pods[0]["metadata"]["uid"])
                backend_live = True

        def send_named(label, outage=False):
            if outage:
                require_backend_absent()
            name = "kb-lab-" + label + "-" + uuid.uuid4().hex
            sender.send(endpoint, name)
            return name

        def delivered(name):
            current = logs("backend") if backend_live else ""
            return name in "\n".join([*backend_log_archive, current])

        try:
            require(cluster not in run("kind", "get", "clusters").split(), "Cluster already exists")
            for tool in versions["tools"]:
                if tool["name"] == "kind":
                    actual = run("kind", "version").strip()
                    require(tool["version"] in actual, "Unexpected kind version")
                else:
                    actual = json.loads(run("kubectl", "version", "--client", "-o", "json"))["clientVersion"]["gitVersion"]
                    require(actual == tool["version"], "Unexpected kubectl version")
                report["versions"][tool["name"]] = actual
            report["versions"]["docker"] = run("docker", "version", "--format", "{{.Server.Version}}").strip()
            created = True
            run("kind", "create", "cluster", "--name", cluster, "--kubeconfig", kubeconfig,
                "--image", versions["node_image"], "--wait", "120s", timeout=360)
            report["versions"]["kubernetes"] = json.loads(kube("version", "-o", "json"))["serverVersion"]["gitVersion"]
            require(report["versions"]["kubernetes"] == versions["kubernetes"], "Unexpected Kubernetes version")
            kube("create", "namespace", "telemetry-lab")
            for name in ("backend", "collector"):
                kube("apply", "-n", "telemetry-lab", "-f", str(HERE / (name + ".yaml")))
                kube("rollout", "status", "deployment/" + name, "-n", "telemetry-lab", "--timeout=180s")
                deployed = json.loads(kube("get", "deployment", name, "-n", "telemetry-lab", "-o", "json"))
                require(deployed["spec"]["template"]["spec"]["containers"][0]["image"] == versions["collector_image"],
                        "Unexpected Collector image")
            report["checks"]["pinned_gateway_and_backend_ready"] = True
            endpoint = start_forward()
            baseline = send_named("baseline")
            wait_for("baseline downstream span", lambda: delivered(baseline))
            report["checks"]["receiver_acceptance_and_downstream_delivery"] = True
            report["backend_pod_uids"] = [backend_pods()[0]["metadata"]["uid"]]
            try:
                require_backend_absent()
            except BackendPresentError:
                report["checks"]["running_backend_rejected_as_outage"] = True
            else:
                raise RuntimeError("Outage guard accepted a running backend")

            # Pod deletion establishes the outage; EndpointSlice updates alone do not.
            backend_available(False)
            retries = logs("collector").count("Exporting failed. Will retry")
            buffered = send_named("buffered", outage=True)
            wait_for("actual retry", lambda: logs("collector").count("Exporting failed. Will retry") > retries, 15)
            require(not delivered(buffered), "Span reached disconnected backend")
            report["checks"]["backend_outage_accepts_then_retries"] = True
            backend_available(True)
            wait_for("buffered span after reconnect", lambda: delivered(buffered), 45)
            report["checks"]["buffered_span_delivered_after_reconnect"] = True

            backend_available(False)
            drops = logs("collector").count("Dropping data")
            retries = logs("collector").count("Exporting failed. Will retry")
            expiry_started = time.monotonic()
            expired = send_named("expired", outage=True)
            wait_for("retry during expiry outage", lambda: logs("collector").count("Exporting failed. Will retry") > retries, 15)
            wait_for("retry exhaustion and data drop", lambda: logs("collector").count("Dropping data") > drops, 90)
            report["retry_expiry_elapsed_seconds"] = round(time.monotonic() - expiry_started, 2)
            require(not delivered(expired), "Expired span reached disconnected backend")
            report["checks"]["retry_budget_exhaustion_observed"] = True
            backend_available(True)
            recovered = send_named("after-expiry")
            wait_for("fresh delivery after expiry", lambda: delivered(recovered))
            time.sleep(5)
            require(not delivered(expired), "Dropped span unexpectedly reappeared")
            report["checks"]["fresh_delivery_recovers_without_expired_span"] = True
            require(len(set(report["backend_pod_uids"])) == 3, "Expected two backend replacements")
            report["checks"]["backend_pod_deletions_and_replacements_verified"] = True

            kube("scale", "deployment/collector", "-n", "telemetry-lab", "--replicas=0")
            kube("wait", "--for=delete", "pod", "-n", "telemetry-lab", "-l", "app=collector", "--timeout=90s")
            try:
                sender.send(endpoint, "kb-lab-gateway-down")
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                report["checks"]["gateway_outage_fails_sender"] = True
            else:
                raise RuntimeError("Sender succeeded with gateway scaled to zero")
            stop_forward()
            kube("scale", "deployment/collector", "-n", "telemetry-lab", "--replicas=1")
            kube("rollout", "status", "deployment/collector", "-n", "telemetry-lab", "--timeout=120s")
            endpoint = start_forward()
            restarted = send_named("gateway-recovered")
            wait_for("delivery after gateway restart", lambda: delivered(restarted))
            report["checks"]["gateway_restart_restores_delivery"] = True
            stop_forward()
            kube("delete", "namespace", "telemetry-lab", "--timeout=120s")
            require(not kube("get", "namespace", "telemetry-lab", "--ignore-not-found", "-o", "name").strip(),
                    "Lab namespace remains")
            report["checks"]["lab_namespace_deleted"] = True
        except Exception as error:
            report["error"] = str(error)
            if created:
                print("Archived backend logs\n" + "\n".join(backend_log_archive), file=sys.stderr)
                for name in ("collector", "backend"):
                    try:
                        print("Diagnostic logs for " + name + "\n" + logs(name), file=sys.stderr)
                    except Exception:
                        pass
            raise
        finally:
            try:
                stop_forward()
                if created:
                    run("kind", "delete", "cluster", "--name", cluster, "--kubeconfig", kubeconfig)
                    require(cluster not in run("kind", "get", "clusters").split(), "Cluster remains")
                    require(not run("docker", "ps", "-a", "--filter", f"label=io.x-k8s.kind.cluster={cluster}",
                                    "--format", "{{.Names}}").strip(), "Node containers remain")
                    report["checks"]["cluster_and_nodes_deleted"] = True
            except Exception as error:
                report["cleanup_error"] = str(error)
                raise
            finally:
                report["status"] = "failed" if "error" in report or "cleanup_error" in report else "passed"
                output = json.dumps(report, indent=2) + "\n"
                if args.report:
                    args.report.write_text(output, encoding="utf-8")
                print(output, end="")


if __name__ == "__main__":
    main()
