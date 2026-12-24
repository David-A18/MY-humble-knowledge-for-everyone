"""Exercise aggregation, persistent restart and the state/offset crash gap in kind."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

import yaml

HERE = Path(__file__).resolve().parent
NAMESPACE = "aggregation-lab"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def run(*command, codes=(0,), timeout=180, input=None):
    result = subprocess.run(command, input=input, capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=timeout)
    require(result.returncode in codes, "Command failed: " + " ".join(command) + "\n" + result.stdout + result.stderr)
    return result


def wait_for(description, check, timeout=150):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = check()
        if result:
            return result
        time.sleep(2)
    raise RuntimeError("Timed out waiting for " + description)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    versions = json.loads((HERE / "lab-versions.json").read_text(encoding="utf-8"))
    report = {"checks": {}, "versions": {"python_runner": sys.version.split()[0],
                                         "kafka": versions["kafka"], "kafka_python": versions["kafka_python"]}}
    with tempfile.TemporaryDirectory(prefix="kb-aggregation-") as directory:
        temporary = Path(directory)
        cluster = temporary.name.replace("_", "-")
        kubeconfig = str(temporary / "kubeconfig")
        report["cluster"] = cluster
        created = False

        def kube(*command, **options):
            return run("kubectl", "--kubeconfig", kubeconfig, "--context", "kind-" + cluster, *command, **options)

        def object_(kind, name):
            result = kube("get", kind, name, "-n", NAMESPACE, "--ignore-not-found", "-o", "json")
            return json.loads(result.stdout) if result.stdout.strip() else {}

        def pod_for(app):
            pods = json.loads(kube("get", "pods", "-n", NAMESPACE, "-l", "app=" + app, "-o", "json").stdout)["items"]
            return next((p for p in pods if not p["metadata"].get("deletionTimestamp")
                         and p.get("status", {}).get("phase") == "Running"), {})

        def rollout(name):
            kube("rollout", "status", "deployment/" + name, "-n", NAMESPACE, "--timeout=180s")

        def client(mode, data=None, optional=False):
            result = kube("exec", "-i", "-n", NAMESPACE, "inspector", "--", "python", "lab-client.py", mode,
                          input=data, codes=(0, 1) if optional else (0,), timeout=45)
            return json.loads(result.stdout) if result.returncode == 0 else None

        def committed(offset):
            result = client("offsets", optional=True)
            return result if result and result["committed"] == offset and result["end"] == offset else False

        def stop(app):
            kube("scale", "deployment/" + app, "-n", NAMESPACE, "--replicas=0")
            kube("wait", "--for=delete", "pod", "-n", NAMESPACE, "-l", "app=" + app, "--timeout=90s")

        def start(app):
            kube("scale", "deployment/" + app, "-n", NAMESPACE, "--replicas=1")
            rollout(app)

        def synthetic(identity, timestamp, amount):
            return json.dumps(dict(id=identity, ts=timestamp, region="eu", amount_cents=amount)) + "\n"

        def auxiliary(name, command, readonly):
            pod = {"apiVersion": "v1", "kind": "Pod", "metadata": {"name": name},
                   "spec": {"restartPolicy": "Never", "containers": [{"name": name,
                            "image": "kb-aggregator:lab", "imagePullPolicy": "Never", "command": command,
                            "env": [{"name": "BOOTSTRAP_SERVERS", "value": "kafka:9092"}],
                            "volumeMounts": [{"name": "state", "mountPath": "/state", "readOnly": readonly}]}],
                            "volumes": [{"name": "state", "persistentVolumeClaim": {"claimName": "aggregate-state"}}]}}
            filename = temporary / (name + ".yaml")
            filename.write_text(yaml.safe_dump(pod), encoding="utf-8")
            kube("apply", "-n", NAMESPACE, "-f", str(filename))

        try:
            require(cluster not in run("kind", "get", "clusters").stdout.split(), "Cluster already exists")
            for tool in versions["tools"]:
                if tool["name"] == "kind":
                    actual = run("kind", "version").stdout.strip()
                    require(tool["version"] in actual, "Unexpected kind version")
                else:
                    actual = json.loads(run("kubectl", "version", "--client", "-o", "json").stdout)["clientVersion"]["gitVersion"]
                    require(actual == tool["version"], "Unexpected kubectl version")
                report["versions"][tool["name"]] = actual
            report["versions"]["docker"] = run("docker", "version", "--format", "{{.Server.Version}}").stdout.strip()
            run("docker", "build", "-t", "kb-aggregator:lab", str(HERE), timeout=360)
            report["versions"]["python_container"] = run("docker", "run", "--rm", "kb-aggregator:lab", "python", "--version").stdout.strip()
            created = True
            run("kind", "create", "cluster", "--name", cluster, "--kubeconfig", kubeconfig,
                "--image", versions["node_image"], "--wait", "120s", timeout=360)
            report["versions"]["kubernetes"] = json.loads(kube("version", "-o", "json").stdout)["serverVersion"]["gitVersion"]
            require(report["versions"]["kubernetes"] == versions["kubernetes"], "Unexpected Kubernetes version")
            run("kind", "load", "docker-image", "kb-aggregator:lab", "--name", cluster)
            kube("create", "namespace", NAMESPACE)
            kube("apply", "-n", NAMESPACE, "-f", str(HERE / "kafka.yaml"))
            rollout("kafka")
            broker = object_("deployment", "kafka")
            require(broker["spec"]["template"]["spec"]["containers"][0]["image"] == versions["kafka_image"], "Unexpected broker image")
            cli = "/opt/kafka/bin/kafka-topics.sh"
            wait_for("broker API", lambda: kube("exec", "-n", NAMESPACE, "deployment/kafka", "--", cli,
                     "--bootstrap-server", "localhost:9092", "--list", codes=(0, 1)).returncode == 0)
            kube("exec", "-n", NAMESPACE, "deployment/kafka", "--", cli, "--bootstrap-server", "localhost:9092",
                 "--create", "--topic", "orders", "--partitions", "1", "--replication-factor", "1")
            kube("apply", "-n", NAMESPACE, "-f", str(HERE / "consumer.yaml"))
            rollout("aggregator")
            auxiliary("inspector", ["python", "-c", "import time; time.sleep(1800)"], True)
            kube("wait", "--for=condition=Ready", "pod/inspector", "-n", NAMESPACE, "--timeout=90s")
            require(client("offsets")["partitions"] == [0], "Expected exactly one partition")
            report["checks"]["single_partition_broker_and_consumer_ready"] = True

            events = (HERE / "events.jsonl").read_text(encoding="utf-8")
            require(client("produce", events)["offsets"] == [0, 1, 2, 3, 4], "Unexpected fixture offsets")
            wait_for("fixture committed position", lambda: committed(5))
            expected = {"watermark": 90, "totals": [
                {"region": "eu", "window_start": 0, "count": 2, "amount_cents": 350, "finalized": True},
                {"region": "eu", "window_start": 120, "count": 1, "amount_cents": 400, "finalized": False}],
                "late_count": 1, "seen_ids": ["a", "b", "c", "late"]}
            require(client("snapshot") == expected, "Wrong totals, watermark, deduplication or late-event state")
            report["checks"]["fixture_totals_duplicates_and_late_events"] = True

            group_cli = (
                "exec", "-n", NAMESPACE, "deployment/kafka", "--",
                "/opt/kafka/bin/kafka-consumer-groups.sh", "--bootstrap-server",
                "localhost:9092", "--describe", "--group", "kb-aggregate-v1",
            )
            state = kube(*group_cli, "--state").stdout
            require("Stable" in state.split(), "Expected an active, stable fixture group")
            assignments = kube(*group_cli, "--members", "--verbose").stdout
            require(
                "orders:0" in assignments.split(),
                f"Expected a member assigned to orders partition 0. CLI output:\n{assignments}",
            )
            report["checks"]["consumer_group_state_and_assignment_visible"] = True
            broker_uid = pod_for("kafka")["metadata"]["uid"]
            consumer_uid = pod_for("aggregator")["metadata"]["uid"]
            consumer_container = pod_for("aggregator")["status"]["containerStatuses"][0]["containerID"]
            stop("kafka")
            failure = client("unavailable", synthetic("not-sent", 130, 999))
            require(failure["failed_as_expected"] and client("snapshot") == expected, "Outage changed saved aggregates")
            require(pod_for("aggregator")["metadata"]["uid"] == consumer_uid, "Consumer was replaced during broker outage")
            report["checks"]["broker_outage_rejects_producer_and_preserves_aggregate"] = True
            start("kafka")
            wait_for("persistent broker offsets", lambda: committed(5))
            require(pod_for("kafka")["metadata"]["uid"] != broker_uid, "Broker Pod was not replaced")
            report["checks"]["broker_pvc_preserves_log_and_group_offset"] = True
            require(client("produce", synthetic("d", 130, 600))["offsets"] == [5], "Broker lost earlier log positions")
            wait_for("delivery after broker recovery", lambda: committed(6))
            expected["watermark"] = 100
            expected["totals"][1].update(count=2, amount_cents=1000)
            expected["seen_ids"] = ["a", "b", "c", "d", "late"]
            require(client("snapshot") == expected, "Wrong post-outage aggregate")
            require(pod_for("aggregator")["metadata"]["uid"] == consumer_uid, "Recovery required replacing the consumer")
            require(pod_for("aggregator")["status"]["containerStatuses"][0]["containerID"] == consumer_container,
                    "Recovery required restarting the consumer process")
            report["checks"]["existing_consumer_recovers_delivery"] = True

            old_uid = pod_for("aggregator")["metadata"]["uid"]
            kube("delete", "pod", pod_for("aggregator")["metadata"]["name"], "-n", NAMESPACE, "--timeout=90s")
            rollout("aggregator")
            wait_for("replacement consumer", lambda: pod_for("aggregator").get("metadata", {}).get("uid") not in (None, old_uid))
            require(client("snapshot") == expected and committed(6), "Consumer replacement changed state or offsets")
            report["checks"]["consumer_pod_restart_preserves_state_and_offsets"] = True

            stop("aggregator")
            auxiliary("crash-consumer", ["python", "crash-after-state.py"], False)
            require(client("produce", synthetic("crash", 140, 700))["offsets"] == [6], "Unexpected crash-event position")
            wait_for("crash Pod failure", lambda: object_("pod", "crash-consumer").get("status", {}).get("phase") == "Failed")
            statuses = object_("pod", "crash-consumer")["status"]["containerStatuses"]
            require(statuses[0]["state"]["terminated"]["exitCode"] == 73, "Crash was not the intended exit")
            expected["watermark"] = 110
            expected["totals"][1].update(count=3, amount_cents=1700)
            expected["seen_ids"] = ["a", "b", "c", "crash", "d", "late"]
            require(client("snapshot") == expected, "State was not committed before crash")
            position = client("offsets")
            require(position["committed"] == 6 and position["end"] == 7, "Crash unexpectedly committed the Kafka offset")
            report["checks"]["abrupt_crash_after_state_before_offset_verified"] = True
            start("aggregator")
            wait_for("replayed event committed", lambda: committed(7))
            require(client("snapshot") == expected, "Crash replay double-counted state")
            require('"outcome": "duplicate"' in kube("logs", "-n", NAMESPACE, "deployment/aggregator").stdout,
                    "No duplicate outcome from crash replay")
            report["checks"]["crash_replay_deduplicates_before_offset_commit"] = True
            require(client("produce", events)["offsets"] == [7, 8, 9, 10, 11], "Wrong replay positions")
            wait_for("complete fixture replay", lambda: committed(12))
            require(client("snapshot") == expected, "Full replay changed aggregates or late count")
            report["checks"]["full_fixture_replay_preserves_aggregate"] = True
            report["final_state"] = expected
            report["final_offsets"] = client("offsets")
            volumes = [object_("pvc", name)["spec"]["volumeName"] for name in ("kafka-data", "aggregate-state")]
            kube("delete", "namespace", NAMESPACE, "--timeout=150s")
            require(not kube("get", "namespace", NAMESPACE, "--ignore-not-found", "-o", "name").stdout.strip(), "Namespace remains")
            for volume in volumes:
                wait_for("PV deletion", lambda: not kube("get", "pv", volume, "--ignore-not-found", "-o", "name").stdout.strip())
            report["checks"]["namespace_claims_and_local_volumes_deleted"] = True
        except Exception as error:
            report["error"] = str(error)
            if created:
                for command in (("get", "pods,pvc", "-n", NAMESPACE, "-o", "wide"),
                                ("get", "pods", "-n", NAMESPACE, "-o", "json"),
                                ("get", "events", "-n", NAMESPACE, "--sort-by=.lastTimestamp"),
                                ("logs", "-n", NAMESPACE, "deployment/kafka"),
                                ("logs", "-n", NAMESPACE, "deployment/aggregator"),
                                ("logs", "-n", NAMESPACE, "deployment/aggregator", "--previous"),
                                ("logs", "-n", NAMESPACE, "crash-consumer")):
                    try:
                        print(kube(*command).stdout, file=sys.stderr)
                    except Exception:
                        pass
            raise
        finally:
            try:
                if created:
                    run("kind", "delete", "cluster", "--name", cluster, "--kubeconfig", kubeconfig)
                    require(cluster not in run("kind", "get", "clusters").stdout.split(), "Cluster remains")
                    require(not run("docker", "ps", "-a", "--filter", f"label=io.x-k8s.kind.cluster={cluster}",
                                    "--format", "{{.Names}}").stdout.strip(), "Node containers remain")
                    report["checks"]["cluster_and_node_containers_deleted"] = True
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
