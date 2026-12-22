"""Exercise synthetic SOPS and kubeseal cryptography without contacting a cluster."""

import argparse
import base64
import copy
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tools-directory", type=Path, required=True)
    parser.add_argument("--openssl", default="openssl")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    suffix = ".exe" if platform.system() == "Windows" else ""
    tools = {n: str((args.tools_directory / (n + suffix)).resolve())
             for n in ("sops", "age-keygen", "kubeseal")}
    checks = {}
    versions = {"python": platform.python_version(), "platform": platform.system()}

    def check(name, passed):
        if not passed:
            raise RuntimeError("Failed assertion: " + name)
        checks[name] = True

    # All inputs are generated synthetic values. Captured command output, keys,
    # ciphertext and plaintext never enter the report or exception messages.
    with tempfile.TemporaryDirectory(prefix="kb-encryption-") as temporary:
        root = Path(temporary)
        env = {k: v for k, v in os.environ.items()
               if not k.upper().startswith("SOPS_") and k not in ("SSH_AUTH_SOCK", "OPENSSL_CONF")}
        for name in ("HOME", "USERPROFILE", "APPDATA", "XDG_CONFIG_HOME", "GNUPGHOME"):
            env[name] = str(root)
        env["KUBECONFIG"] = str(root / "no-cluster-config")

        def run(tool, *arguments, content=None, identity=None, expected_error=None):
            command = [tools.get(tool, tool), *map(str, arguments)]
            selected = env.copy()
            selected["SOPS_AGE_KEY_FILE"] = str(identity or root / "absent-key.txt")
            result = subprocess.run(command, input=content, capture_output=True,
                                    text=True, encoding="utf-8", env=selected,
                                    cwd=root, timeout=60)
            if expected_error is None:
                if result.returncode:
                    raise RuntimeError(f"{Path(command[0]).name} failed with status {result.returncode}")
            elif result.returncode == 0 or expected_error.lower() not in result.stderr.lower():
                raise RuntimeError("Expected specific rejection from " + Path(command[0]).name)
            return result.stdout

        versions["sops"] = run("sops", "--version", "--disable-version-check").strip()
        versions["age_keygen"] = run("age-keygen", "-version").strip()
        versions["kubeseal"] = run("kubeseal", "--version").strip()
        versions["openssl"] = run(args.openssl, "version").strip()
        check("pinned_tool_versions", "3.13.3" in versions["sops"]
              and versions["age_keygen"] == "v1.4.0" and "0.41.2" in versions["kubeseal"])

        old_key, new_key = root / "old-key.txt", root / "new-key.txt"
        for path in (old_key, new_key):
            run("age-keygen", "-o", path)
        old_recipient = run("age-keygen", "-y", old_key).strip()
        new_recipient = run("age-keygen", "-y", new_key).strip()
        check("independent_default_hybrid_identities", old_recipient != new_recipient
              and old_recipient.startswith("age1pq1") and new_recipient.startswith("age1pq1"))

        source = {"apiVersion": "v1", "kind": "Secret", "type": "Opaque",
                  "metadata": {"name": "demo", "namespace": "encryption-lab"},
                  "data": {"password": base64.b64encode(b"synthetic-only-password").decode()}}
        plain = root / "secret.json"
        plain.write_text(json.dumps(source), encoding="utf-8")

        config, encrypted = root / ".sops.yaml", root / "secret.enc.json"

        def configure(recipient):
            config.write_text(json.dumps({"creation_rules": [{"path_regex": r"secret.*\.json$",
                              "encrypted_regex": "^(data|stringData)$", "age": recipient}]}),
                              encoding="utf-8")

        configure(old_recipient)
        encrypted.write_text(run("sops", "--config", config, "encrypt", plain), encoding="utf-8")
        original_ciphertext = json.loads(encrypted.read_text(encoding="utf-8"))
        check("selective_encryption_preserves_metadata",
              original_ciphertext["metadata"] == source["metadata"]
              and original_ciphertext["data"]["password"].startswith("ENC[AES256_GCM,")
              and source["data"]["password"] not in encrypted.read_text(encoding="utf-8"))

        def decrypt(path, key):
            return json.loads(run("sops", "decrypt", path, identity=key))

        check("original_identity_roundtrip", decrypt(encrypted, old_key) == source)
        for label, key in (("missing_identity_rejected", None), ("wrong_identity_rejected", new_key)):
            run("sops", "decrypt", encrypted, identity=key, expected_error="Failed to get the data key")
            check(label, True)
        tampered = copy.deepcopy(original_ciphertext)
        tampered["metadata"]["namespace"] = "tampered"
        altered = root / "tampered.json"
        altered.write_text(json.dumps(tampered), encoding="utf-8")
        run("sops", "decrypt", altered, identity=old_key, expected_error="MAC mismatch")
        check("unencrypted_metadata_tampering_rejected", True)

        history = root / "historical.enc.json"
        shutil.copyfile(encrypted, history)
        configure(new_recipient)
        run("sops", "updatekeys", "--yes", encrypted, identity=old_key)
        updated = json.loads(encrypted.read_text(encoding="utf-8"))
        check("updatekeys_rewraps_without_reencrypting_values", updated["data"] == original_ciphertext["data"]
              and [x["recipient"] for x in updated["sops"]["age"]] == [new_recipient]
              and decrypt(encrypted, new_key) == source)
        run("sops", "decrypt", encrypted, identity=old_key, expected_error="Failed to get the data key")
        check("removed_recipient_cannot_open_current_file", True)
        run("sops", "rotate", "--in-place", encrypted, identity=new_key)
        rotated = json.loads(encrypted.read_text(encoding="utf-8"))
        check("rotate_reencrypts_values_preserving_plaintext", rotated["data"] != updated["data"]
              and decrypt(encrypted, new_key) == source)
        check("old_key_still_opens_historical_ciphertext", decrypt(history, old_key) == source)
        backup = root / "backup-key.txt"
        shutil.copyfile(new_key, backup)
        new_key.unlink()
        run("sops", "decrypt", encrypted, identity=new_key, expected_error="Failed to get the data key")
        shutil.copyfile(backup, new_key)
        check("restored_age_backup_recovers_current_file", decrypt(encrypted, new_key) == source)

        # A local, short-lived test certificate stands in for a controller's
        # public certificate. This does not install or exercise its controller.
        openssl_config = root / "openssl.cnf"
        openssl_config.write_text("", encoding="utf-8")
        key, cert = root / "sealing-key.pem", root / "sealing-cert.pem"
        other_key, other_cert = root / "unrelated-key.pem", root / "unrelated-cert.pem"
        for private, public in ((key, cert), (other_key, other_cert)):
            run(args.openssl, "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-sha256",
                "-days", "1", "-subj", "/CN=synthetic-encryption-lab", "-config", openssl_config,
                "-keyout", private, "-out", public)

        def seal(scope):
            return json.loads(run("kubeseal", "--cert", cert, "--scope", scope,
                                  "--format", "json", content=json.dumps(source)))

        def recover(obj, private=key, expected_error=None):
            output = run("kubeseal", "--recovery-unseal", "--recovery-private-key", private,
                         "--format", "json", content=json.dumps(obj), expected_error=expected_error)
            return json.loads(output) if expected_error is None else None

        def moved(obj, name="demo", namespace="encryption-lab"):
            obj = copy.deepcopy(obj)
            for meta in (obj["metadata"], obj["spec"]["template"]["metadata"]):
                meta.update(name=name, namespace=namespace)
            return obj

        strict = seal("strict")
        check("strict_seal_offline_recovery", recover(strict)["data"] == source["data"]
              and source["data"]["password"] not in json.dumps(strict))
        for label, obj in (("strict_rename_rejected", moved(strict, name="renamed")),
                           ("strict_namespace_move_rejected", moved(strict, namespace="elsewhere"))):
            recover(obj, expected_error="no key could decrypt secret")
            check(label, True)
        recover(strict, private=other_key, expected_error="no key could decrypt secret")
        check("wrong_sealing_key_rejected", True)
        namespace_wide = seal("namespace-wide")
        check("namespace_scope_allows_rename", recover(moved(namespace_wide, name="renamed"))["data"] == source["data"])
        recover(moved(namespace_wide, namespace="elsewhere"), expected_error="no key could decrypt secret")
        check("namespace_scope_rejects_namespace_move", True)
        cluster_wide = seal("cluster-wide")
        check("cluster_scope_allows_both_moves", recover(moved(cluster_wide, "renamed", "elsewhere"))["data"] == source["data"])
        sealing_backup = root / "sealing-backup.pem"
        shutil.copyfile(key, sealing_backup)
        key.unlink()
        shutil.copyfile(sealing_backup, key)
        check("restored_sealing_backup_recovers_file", recover(strict)["data"] == source["data"])

    check("private_files_removed", not root.exists())
    report = {"mode": "local-cryptography", "status": "passed", "checks": checks,
              "versions": versions,
              "scope": "synthetic file cryptography; no cluster, Vault, KMS, Flux or credential authority"}
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
