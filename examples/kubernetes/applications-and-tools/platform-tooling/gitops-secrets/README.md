# Local GitOps encryption exercise

Use the [tutorial](../../../../../knowledge/kubernetes/applications-and-tools/platform-tooling/gitops-encryption-lab.md) to run actual SOPS and kubeseal file operations. All inputs and keys are generated synthetic test material in a temporary directory. No cluster or cloud service is contacted by the runner.

| File | Purpose |
| --- | --- |
| [Version manifest](lab-versions.json) | Official release URLs and verified SHA256 asset digests for Linux/Windows amd64. |
| [Tool installer](install-tools.py) | Download and verify executables into an empty external directory. |
| [Runner](validate-encryption.py) | Exercise encryption, identity failures, integrity, key changes, scope restrictions and recovery. |
| [Local evidence](local-evidence.json) | Actual 21-check Windows result from 2026-12-17. |

From the repository root, after choosing an empty external tools directory:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/install-tools.py --directory /absolute/path/to/lab-tools
python examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/validate-encryption.py --tools-directory /absolute/path/to/lab-tools --report encryption-report.json
```

What it does: installs SOPS 3.13.3, age-keygen 1.4.0 and kubeseal 0.41.2, then runs 21 checks using Python and host OpenSSL. Replace the path and supply `--openssl` if necessary. The installer supports Linux/Windows amd64; other platforms need their own verified installations. Test files are removed automatically; downloaded tools and the optional report remain outside the test directory.

The [workflow](../../../../../.github/workflows/secret-delivery-lab.yml) runs the exercise on Linux and Windows. This is offline file-cryptography evidence, not Flux/KMS/Vault/controller, RBAC or production recovery evidence. Do not upload private test files or replace the synthetic input with real credentials.

[Back to examples](../../../../README.md)
