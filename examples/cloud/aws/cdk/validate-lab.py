"""Synthesize both examples and exercise their contracts without AWS calls."""
import argparse
from copy import deepcopy
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
MARKER = "CDK_CONTRACT_REPORT="


def run(command, cwd=ROOT, env=None):
    result = subprocess.run(command, cwd=cwd, env=env, text=True,
                            encoding="utf-8", capture_output=True, timeout=600)
    if result.returncode:
        raise RuntimeError(f"Command failed ({result.returncode}): {command}\n"
                           f"{result.stdout}\n{result.stderr}")
    return result.stdout


def fixtures(template):
    """Change exactly one declared control per negative case."""
    resources = template["Resources"]
    bucket_id = next(k for k, v in resources.items() if v["Type"] == "AWS::S3::Bucket")
    policy_id = next(k for k, v in resources.items() if v["Type"] == "AWS::S3::BucketPolicy")
    cases = [("baseline-before", deepcopy(template), True)]
    tagged = deepcopy(template)
    tagged["Resources"][bucket_id]["Properties"]["Tags"] = [{"Key": "Purpose", "Value": "lab"}]
    cases.append(("harmless-tags", tagged, True))
    names = ["missing-explicit-encryption", "BlockPublicAcls", "BlockPublicPolicy",
             "IgnorePublicAcls", "RestrictPublicBuckets", "versioning-suspended",
             "deletion-delete", "replacement-delete", "missing-policy", "tls-allow",
             "tls-condition-true", "restricted-principal", "bucket-only-resource",
             "object-only-resource", "extra-condition", "wrong-policy-bucket"]
    for name in names:
        changed = deepcopy(template)
        bucket = changed["Resources"][bucket_id]
        props = bucket["Properties"]
        policy = changed["Resources"][policy_id]["Properties"]
        statement = policy["PolicyDocument"]["Statement"][0]
        if name == "missing-explicit-encryption":
            del props["BucketEncryption"]
        elif name in ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"):
            props["PublicAccessBlockConfiguration"][name] = False
        elif name == "versioning-suspended":
            props["VersioningConfiguration"]["Status"] = "Suspended"
        elif name == "deletion-delete":
            bucket["DeletionPolicy"] = "Delete"
        elif name == "replacement-delete":
            bucket["UpdateReplacePolicy"] = "Delete"
        elif name == "missing-policy":
            del changed["Resources"][policy_id]
        elif name == "tls-allow":
            statement["Effect"] = "Allow"
        elif name == "tls-condition-true":
            statement["Condition"]["Bool"]["aws:SecureTransport"] = "true"
        elif name == "restricted-principal":
            statement["Principal"] = {"AWS": "arn:aws:iam::111111111111:role/OnlyThisRole"}
        elif name == "bucket-only-resource":
            statement["Resource"] = statement["Resource"][:1]
        elif name == "object-only-resource":
            statement["Resource"] = statement["Resource"][1:]
        elif name == "extra-condition":
            statement["Condition"]["StringEquals"] = {"aws:SourceVpce": "vpce-example"}
        elif name == "wrong-policy-bucket":
            policy["Bucket"] = "different-lab-bucket"
        cases.append((name, changed, False))
    cases.append(("baseline-after", deepcopy(template), True))
    return cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node 24 must be on PATH")
    ts = ROOT / "typescript"
    tsx = ts / "node_modules/tsx/dist/cli.mjs"
    commands = {"typescript": [node, str(tsx), str(ts / "test.ts")],
                "python": [sys.executable, str(ROOT / "python/test_stack.py")]}
    report = {"scope": "local synthesis and contract regression; no AWS deployment",
              "versions": {"python": sys.version.split()[0], "node": run([node, "--version"]).strip(),
                           "aws-cdk-lib": importlib.metadata.version("aws-cdk-lib"),
                           "constructs": importlib.metadata.version("constructs")}, "languages": {}}
    with tempfile.TemporaryDirectory(prefix="kb-cdk-contract-") as temporary:
        temp = Path(temporary)
        templates = {}
        for language, command in commands.items():
            project = ROOT / language
            run(command, cwd=project)
            synth = ([node, str(tsx), str(project / "app.ts")] if language == "typescript"
                     else [sys.executable, str(project / "app.py")])
            env = dict(os.environ, CDK_OUTDIR=str(temp / language))
            run(synth, cwd=project, env=env)
            templates[language] = json.loads((temp / language / "KbDocsLab.template.json").read_text(encoding="utf-8"))
        if templates["typescript"]["Resources"] != templates["python"]["Resources"]:
            raise AssertionError("Cross-language resources differ, including logical IDs")
        report["equivalent_resources"] = True
        for language, command in commands.items():
            cases = []
            for name, template, accepted in fixtures(templates[language]):
                path = temp / f"{language}-{name}.json"
                path.write_text(json.dumps(template), encoding="utf-8")
                cases.append({"name": name, "path": str(path), "accepted": accepted})
            manifest = temp / f"{language}-cases.json"
            manifest.write_text(json.dumps(cases), encoding="utf-8")
            output = run(command + ["--cases", str(manifest)], cwd=ROOT / language)
            line = next(line for line in output.splitlines() if line.startswith(MARKER))
            report["languages"][language] = json.loads(line[len(MARKER):])
            # A corrupt fixture must be an execution error, not a passed rejection.
            bad = temp / f"{language}-invalid.json"
            bad.write_text("{not valid JSON", encoding="utf-8")
            manifest.write_text(json.dumps([{"name": "invalid-json", "path": str(bad), "accepted": False}]), encoding="utf-8")
            failed = subprocess.run(command + ["--cases", str(manifest)], cwd=ROOT / language,
                                    capture_output=True, text=True, encoding="utf-8", timeout=600)
            if not failed.returncode or MARKER in failed.stdout:
                raise AssertionError(f"{language}: malformed input counted as a contract result")
        report["malformed_input_fails"] = True
    report["temporary_directory_removed"] = not temp.exists()
    if not report["temporary_directory_removed"]:
        raise AssertionError("Temporary output remains")
    result = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.write_text(result, encoding="utf-8")
    print(result, end="")


if __name__ == "__main__":
    main()
