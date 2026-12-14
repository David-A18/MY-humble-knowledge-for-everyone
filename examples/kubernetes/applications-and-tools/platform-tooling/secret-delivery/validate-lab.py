"""Exercise synthetic ESO delivery in a private kind cluster; never call a cloud store."""
import argparse
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import urllib.request

import yaml

HERE = Path(__file__).resolve().parent
NS = "secret-lab"
SYSTEM = "eso-system"
KEY = "/lesson/password"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def run(*command, codes=(0,), timeout=180):
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=timeout)
    # Do not forward captured Secret JSON or application response values into logs.
    require(result.returncode in codes, f"Command failed: {command[0]} {command[1:3]}\n{result.stderr}")
    return result


def wait_for(description, check, timeout=180):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = check()
        if result:
            return result
        time.sleep(2)
    raise RuntimeError("Timed out waiting for " + description)


def render(versions, directory):
    asset = versions["chart"]
    request = urllib.request.Request(asset["url"], headers={"User-Agent": "KnowledgeBaseLab"})
    with urllib.request.urlopen(request, timeout=90) as response:
        raw = response.read()
    require(hashlib.sha256(raw).hexdigest() == asset["sha256"], "Chart SHA256 mismatch")
    chart = directory / "chart.tgz"
    chart.write_bytes(raw)
    require(run("helm", "version", "--template", "{{.Version}}").stdout.strip() == versions["helm"],
            "Unexpected Helm renderer version")
    text = run("helm", "template", "eso", str(chart), "--namespace", SYSTEM,
               "--kube-version", versions["kubernetes"].lstrip("v"), "--include-crds", "--skip-tests").stdout
    docs = [doc for doc in yaml.safe_load_all(text) if doc]
    crds = [doc for doc in docs if doc["kind"] == "CustomResourceDefinition"]
    deployments = [doc for doc in docs if doc["kind"] == "Deployment"]
    require(len(deployments) == 3, "Expected controller, webhook and certificate controller")
    for doc in deployments:
        for container in doc["spec"]["template"]["spec"]["containers"]:
            require(container["image"].split(":")[-1].lstrip("v") == versions["eso"], "Unexpected chart app version")
            require(container["image"].startswith("ghcr.io/external-secrets/external-secrets:"), "Unexpected image repository")
            container["image"] = versions["controller_image"]
    for name in ("externalsecrets.external-secrets.io", "secretstores.external-secrets.io"):
        crd = next(doc for doc in crds if doc["metadata"]["name"] == name)
        require(any(v["name"] == "v1" and v["served"] and v["storage"] for v in crd["spec"]["versions"]),
                "Pinned CRDs must serve and store v1")
    crd_path, controller_path = directory / "crds.yaml", directory / "controller.yaml"
    crd_path.write_text(yaml.safe_dump_all(crds), encoding="utf-8")
    controller_path.write_text(yaml.safe_dump_all(doc for doc in docs if doc not in crds), encoding="utf-8")
    controller = next(doc for doc in deployments if not doc["metadata"]["name"].endswith(("webhook", "cert-controller")))
    return crd_path, controller_path, deployments, controller


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-only", action="store_true", help="Check the pinned chart locally; no cluster access")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    versions = json.loads((HERE / "lab-versions.json").read_text(encoding="utf-8"))
    report = {"mode": "render-only" if args.render_only else "cluster", "checks": {}, "versions": {"python": sys.version.split()[0], "pyyaml": yaml.__version__, "eso": versions["eso"], "helm": versions["helm"]},
              "scope": "synthetic fake-provider delivery; no external-provider authorization or real credential revocation"}
    with tempfile.TemporaryDirectory(prefix="kb-secret-") as temporary:
        directory = Path(temporary)
        crds, controller_yaml, deployments, controller = render(versions, directory)
        report["checks"]["checksum_pinned_chart_and_v1_render"] = True
        if not args.render_only:
            cluster = directory.name.replace("_", "-")
            kubeconfig, context = str(directory / "kubeconfig"), "kind-" + cluster
            report["cluster"] = cluster
            created = False

            def kube(*command, **options):
                return run("kubectl", "--kubeconfig", kubeconfig, "--context", context, *command, **options)

            def obj(kind, name, namespace=NS):
                command = ["get", kind, name, "--ignore-not-found", "-o", "json"]
                if namespace:
                    command += ["-n", namespace]
                result = kube(*command)
                return json.loads(result.stdout) if result.stdout.strip() else {}

            def apply(doc, name):
                path = directory / (name + ".yaml")
                path.write_text(yaml.safe_dump(doc), encoding="utf-8")
                kube("apply", "-f", str(path))

            def patch(kind, name, value, namespace=NS):
                kube("patch", kind, name, "-n", namespace, "--type=merge", "-p", json.dumps(value))

            def condition(name, wanted):
                return any(c["type"] == "Ready" and c["status"] == wanted
                           for c in obj("externalsecret", name).get("status", {}).get("conditions", []))

            def secret_is(name, expected):
                data = obj("secret", name).get("data", {}).get("password", "")
                return base64.b64decode(data).decode() == expected

            def source(value):
                patch("secretstore", "synthetic", {"spec": {"provider": {"fake": {"data": [{"key": KEY, "value": value}]}}}})

            def external(name, refresh="Periodic", creation="Owner"):
                doc = yaml.safe_load((HERE / "external-secret.yaml").read_text(encoding="utf-8"))
                doc["metadata"]["name"] = name
                doc["spec"]["target"]["name"] = name
                doc["spec"]["refreshPolicy"] = refresh
                doc["spec"]["target"]["creationPolicy"] = creation
                apply(doc, name)

            def pod():
                items = json.loads(kube("get", "pods", "-n", NS, "-l", "app=consumer", "-o", "json").stdout)["items"]
                ready = [p for p in items if not p["metadata"].get("deletionTimestamp") and
                         any(c["type"] == "Ready" and c["status"] == "True" for c in p.get("status", {}).get("conditions", []))]
                return ready[0] if len(ready) == 1 else None

            def http(path, credential=None):
                script = ("import json,urllib.request,urllib.error; "
                          f"r=urllib.request.Request('http://127.0.0.1:8080/{path}',headers=" +
                          repr({"Authorization": "Bearer " + credential} if credential else {}) + ");\n"
                          "try:\n with urllib.request.urlopen(r,timeout=5) as x: print(json.dumps({'status':x.status,'body':json.load(x)}))\n"
                          "except urllib.error.HTTPError as e: print(json.dumps({'status':e.code}))\n")
                current = pod()
                require(current is not None, "No single ready consumer")
                return json.loads(kube("exec", "-n", NS, current["metadata"]["name"], "--", "python", "-c", script).stdout)

            def snapshot():
                current = pod()
                container = current["status"]["containerStatuses"][0]
                return (current["metadata"]["uid"], container["containerID"], container["restartCount"])

            try:
                require(cluster not in run("kind", "get", "clusters").stdout.split(), "Refusing an existing cluster")
                require(versions["tools"][0]["version"] in run("kind", "version").stdout, "Unexpected kind version")
                require(json.loads(run("kubectl", "version", "--client", "-o", "json").stdout)["clientVersion"]["gitVersion"] == versions["tools"][1]["version"], "Unexpected kubectl version")
                report["versions"]["kind"] = versions["tools"][0]["version"]
                report["versions"]["kubectl"] = versions["tools"][1]["version"]
                report["versions"]["docker"] = run("docker", "version", "--format", "{{.Server.Version}}").stdout.strip()
                created = True
                run("kind", "create", "cluster", "--name", cluster, "--kubeconfig", kubeconfig,
                    "--image", versions["node_image"], "--wait", "120s", timeout=420)
                server = json.loads(kube("version", "-o", "json").stdout)["serverVersion"]["gitVersion"]
                require(server == versions["kubernetes"], "Unexpected Kubernetes server")
                report["versions"]["kubernetes"] = server
                kube("create", "namespace", SYSTEM)
                kube("apply", "--server-side", "--field-manager=kb-secret-lab", "-f", str(crds), timeout=180)
                for name in ("externalsecrets.external-secrets.io", "secretstores.external-secrets.io"):
                    kube("wait", "--for=condition=Established", "crd/" + name, "--timeout=90s")
                kube("apply", "--server-side", "--field-manager=kb-secret-lab", "-n", SYSTEM, "-f", str(controller_yaml))
                for deployment in deployments:
                    kube("rollout", "status", "deployment/" + deployment["metadata"]["name"], "-n", SYSTEM, "--timeout=240s", timeout=260)
                report["checks"]["pinned_controller_ready"] = True
                report["controller_image"] = versions["controller_image"]
                kube("create", "namespace", NS)
                kube("label", "namespace", NS, "pod-security.kubernetes.io/enforce=restricted", "pod-security.kubernetes.io/enforce-version=v1.37")
                kube("apply", "-f", str(HERE / "store.yaml"))
                kube("wait", "--for=condition=Ready", "secretstore/synthetic", "-n", NS, "--timeout=90s")
                external("periodic")
                wait_for("initial owned secret", lambda: condition("periodic", "True") and secret_is("periodic", "lesson-v1"))
                secret = obj("secret", "periodic")
                uid = secret["metadata"]["uid"]
                owner = obj("externalsecret", "periodic")["metadata"]["uid"]
                require(any(r["uid"] == owner and r.get("controller") for r in secret["metadata"]["ownerReferences"]), "Wrong target owner")
                report["checks"]["periodic_owner_secret_created"] = True
                kube("create", "configmap", "consumer-code", "-n", NS, "--from-file=app.py=" + str(HERE / "app.py"))
                workload = yaml.safe_load((HERE / "consumer.yaml").read_text(encoding="utf-8"))
                require(workload["spec"]["template"]["spec"]["containers"][0]["image"] == versions["app_image"], "Unexpected consumer image")
                apply(workload, "consumer")
                wait_for("ready consumer", pod)
                report["versions"]["consumer_python"] = kube("exec", "-n", NS, pod()["metadata"]["name"], "--", "python", "--version").stdout.strip()
                original = snapshot()
                require(http("auth", "lesson-v1")["status"] == 200 and all(http("state")["body"].values()), "Initial consumer mismatch")
                report["checks"]["initial_consumer_accepts_original"] = True
                source("lesson-v2")
                wait_for("periodic update", lambda: secret_is("periodic", "lesson-v2") and condition("periodic", "True"))
                require(obj("secret", "periodic")["metadata"]["uid"] == uid, "Target replaced during refresh")
                report["checks"]["periodic_refresh_updates_same_secret"] = True
                wait_for("projected file and application reload", lambda: http("auth", "lesson-v2")["status"] == 200)
                state = http("state")["body"]
                require(http("auth", "lesson-v1")["status"] == 401 and state["file_nonempty"] and not state["env_matches_file"] and not state["subpath_matches_file"], "Expected stale env and subPath")
                require(snapshot() == original, "Consumer restarted during projected-file refresh")
                report["checks"]["projected_file_refresh_without_restart"] = True
                kube("rollout", "restart", "deployment/consumer", "-n", NS)
                kube("rollout", "status", "deployment/consumer", "-n", NS, "--timeout=120s")
                wait_for("new consumer", lambda: pod() and snapshot()[0] != original[0])
                require(all(http("state")["body"].values()), "Restart did not reload env and subPath")
                report["checks"]["restart_refreshes_environment_and_subpath"] = True
                patch("externalsecret", "periodic", {"spec": {"data": [{"secretKey": "password", "remoteRef": {"key": "/missing"}}]}})
                wait_for("failed provider read", lambda: condition("periodic", "False"))
                require(secret_is("periodic", "lesson-v2") and http("auth", "lesson-v2")["status"] == 200, "Retain did not preserve the last target")
                report["checks"]["missing_key_not_ready_retains_target"] = True
                patch("externalsecret", "periodic", {"spec": {"data": [{"secretKey": "password", "remoteRef": {"key": KEY}}]}})
                wait_for("reference recovery", lambda: condition("periodic", "True"))
                report["checks"]["restored_reference_recovers"] = True
                external("onchange", "OnChange")
                external("once", "CreatedOnce")
                external("orphan", creation="Orphan")
                wait_for("additional policy baselines", lambda: all(secret_is(n, "lesson-v2") for n in ("onchange", "once", "orphan")))
                once_uid = obj("secret", "once")["metadata"]["uid"]
                source("lesson-v3")
                wait_for("live periodic source update", lambda: secret_is("periodic", "lesson-v3"))
                # Bound the negative observation while the same controller demonstrably reconciles Periodic.
                until = time.monotonic() + 8
                while time.monotonic() < until:
                    require(secret_is("onchange", "lesson-v2") and secret_is("once", "lesson-v2"), "Unexpected automatic policy refresh")
                    time.sleep(1)
                report["checks"]["onchange_and_createdonce_hold_during_source_change"] = True
                kube("annotate", "externalsecret", "onchange", "-n", NS, "force-sync=lesson-three", "--overwrite")
                wait_for("OnChange metadata trigger", lambda: secret_is("onchange", "lesson-v3"))
                report["checks"]["onchange_annotation_refreshes"] = True
                kube("delete", "secret", "once", "-n", NS, "--wait=true")
                wait_for("CreatedOnce Owner target recreation", lambda: secret_is("once", "lesson-v3"))
                require(obj("secret", "once")["metadata"]["uid"] != once_uid, "Expected a recreated target")
                report["checks"]["createdonce_owner_recreates_deleted_target"] = True
                name = controller["metadata"]["name"]
                labels = ",".join(k + "=" + v for k, v in controller["spec"]["selector"]["matchLabels"].items())
                wait_for("application consuming third value", lambda: http("auth", "lesson-v3")["status"] == 200)
                kube("scale", "deployment/" + name, "-n", SYSTEM, "--replicas=0")
                wait_for("controller Pod deletion", lambda: not json.loads(kube("get", "pods", "-n", SYSTEM, "-l", labels, "-o", "json").stdout)["items"])
                source("lesson-v4")
                external("pending")
                until = time.monotonic() + 8
                while time.monotonic() < until:
                    require(secret_is("periodic", "lesson-v3") and not obj("secret", "pending"), "Unexpected reconciliation without controller")
                    time.sleep(1)
                require(http("auth", "lesson-v3")["status"] == 200, "Existing consumer failed during controller outage")
                report["checks"]["controller_outage_preserves_existing_blocks_new_sync"] = True
                kube("scale", "deployment/" + name, "-n", SYSTEM, "--replicas=1")
                kube("rollout", "status", "deployment/" + name, "-n", SYSTEM, "--timeout=180s")
                wait_for("controller recovery delivery", lambda: secret_is("periodic", "lesson-v4") and secret_is("pending", "lesson-v4") and condition("periodic", "True"))
                wait_for("application fourth value", lambda: http("auth", "lesson-v4")["status"] == 200)
                report["checks"]["controller_recovery_delivers_latest"] = True
                kube("delete", "externalsecret", "periodic", "-n", NS, "--wait=true")
                wait_for("owner garbage collection despite deletionPolicy Retain", lambda: not obj("secret", "periodic"))
                report["checks"]["owner_delete_garbage_collects_despite_retain"] = True
                wait_for("orphan latest value", lambda: secret_is("orphan", "lesson-v4"))
                orphan = obj("secret", "orphan")
                require(not orphan["metadata"].get("ownerReferences"), "Orphan unexpectedly has an owner")
                kube("delete", "externalsecret", "orphan", "-n", NS, "--wait=true")
                require(secret_is("orphan", "lesson-v4") and obj("secret", "orphan")["metadata"]["uid"] == orphan["metadata"]["uid"], "Orphan target not retained")
                report["checks"]["orphan_delete_keeps_target"] = True
            finally:
                if created:
                    try:
                        for namespace in (NS, SYSTEM):
                            kube("delete", "namespace", namespace, "--ignore-not-found", "--wait=true", "--timeout=90s", timeout=100)
                        report["checks"]["namespaces_removed"] = not obj("namespace", NS, "") and not obj("namespace", SYSTEM, "")
                    finally:
                        run("kind", "delete", "cluster", "--name", cluster, timeout=180)
                        report["checks"]["isolated_cluster_removed"] = cluster not in run("kind", "get", "clusters").stdout.split()
    report["checks"]["private_files_removed"] = not directory.exists()
    require(all(report["checks"].values()), "A cleanup assertion failed")
    report["status"] = "passed"
    output = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
