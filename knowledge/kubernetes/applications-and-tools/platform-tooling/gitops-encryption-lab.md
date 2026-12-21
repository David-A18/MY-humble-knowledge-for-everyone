---
type: Tutorial
title: Test GitOps encryption and key recovery locally
description: Run real SOPS and kubeseal file operations with synthetic values, negative scope tests and disposable private keys.
tags: [kubernetes, platform-tooling, gitops, secrets, lab]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: sops-keys
  resource: https://getsops.io/docs/usage/key-management/
  title: SOPS recipient updates and data-key rotation
- id: sops-integrity
  resource: https://getsops.io/docs/usage/common-operations/
  title: SOPS encryption and integrity behavior
- id: age-release
  resource: https://github.com/FiloSottile/age/releases/tag/v1.4.0
  title: age 1.4 default hybrid keys
- id: sealed-secrets
  resource: https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md
  title: Sealed Secrets scope and offline recovery
- id: sops-release
  resource: https://github.com/getsops/sops/releases/tag/v3.13.3
  title: Official SOPS 3.13.3 release
- id: sealed-release
  resource: https://github.com/bitnami/sealed-secrets/releases/tag/v0.41.2
  title: Official kubeseal 0.41.2 release
---

# Test GitOps encryption and key recovery locally

This exercise encrypts a synthetic Secret, checks which keys can recover it, and deliberately changes metadata to trigger failures. It uses actual SOPS and kubeseal commands with fresh local keys. No Kubernetes cluster or cloud credentials are required.

From the repository root, after installing the tools below:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/validate-encryption.py --tools-directory /absolute/path/to/empty-lab-tools --report encryption-report.json
```

What it does: runs 21 assertions, prints only results and versions, and writes an optional report. Replace the tools path with the directory you populated during installation; it must contain `sops`, `age-keygen` and `kubeseal` for your platform. You also need Python 3.13 and an OpenSSL executable. No Python packages are required.

## Install the pinned tools

Choose a new, empty tools directory outside the repository. This example uses a placeholder path:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/install-tools.py --directory /absolute/path/to/empty-lab-tools
```

What it does: selects Linux amd64 or Windows amd64 release assets, verifies their SHA256 digests against the committed [version manifest](../../../../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/lab-versions.json), and writes only the selected executables. It refuses to overwrite a nonempty directory. Downloads require access to official GitHub release assets.[^sops-release][^age-release][^sealed-release]

The pins are SOPS 3.13.3, age-keygen 1.4.0 and kubeseal 0.41.2. OpenSSL is supplied by the host; its exact version is recorded rather than claimed as pinned. On Windows, pass an explicit path if it is not on `PATH`:

```powershell
python examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/validate-encryption.py --tools-directory 'C:/Temp/empty-lab-tools' --openssl 'C:/Program Files/Git/usr/bin/openssl.exe' --report encryption-report.json
```

What it does: uses the OpenSSL bundled with that example Git installation. Replace both paths with your actual installations. The recorded local run used a different user-local Git path; the command does not install Git or OpenSSL.

## Observe the SOPS transitions

The runner creates a private temporary directory, redirects home/config discovery there, clears inherited SOPS identity settings and supplies explicit test identities. It generates two independent age hybrid identities using the 1.4 default. Public recipients can encrypt; private identities are required to decrypt.[^age-release]

| Stage | Required observation |
| --- | --- |
| Encrypt and decrypt | Selected Secret data is encrypted, metadata remains readable, and the original identity recovers the exact input. |
| Remove access | Missing and unrelated identities fail specifically at data-key recovery. |
| Modify metadata | An unencrypted namespace edit fails the integrity check. |
| Replace recipient | `updatekeys` changes the wrapping recipient while the encrypted payload values remain identical. The new key works; the removed key cannot open the current file. |
| Rotate data key | `rotate` changes the encrypted payload while preserving the original plaintext. |
| Read history | The old key still opens the saved historical ciphertext. |
| Recover | Removing the current identity prevents decryption; restoring its backup recovers the file. |

These observations distinguish recipient wrapping from data-key rotation and historical access. Removing a recipient does not undo prior disclosure, and rotating encryption material does not change the application's real password.[^sops-keys] The metadata test uses the normal integrity boundary, without `mac_only_encrypted`.[^sops-integrity]

## Observe Sealed Secrets scope

The runner generates short-lived, self-signed RSA test certificates using OpenSSL. A certificate stands in for a controller's public certificate solely for this offline exercise. It seals synthetic data and recovers it using `kubeseal --recovery-unseal` with the corresponding private key.[^sealed-secrets]

The required outcomes are:

- Strict scope recovers normally but rejects a rename, a namespace move and an unrelated private key.
- Namespace-wide scope permits a rename but rejects a namespace move.
- Cluster-wide scope permits both moves.
- A restored private-key backup recovers the original sealed file.

The movement tests change both object and template metadata, then require a specific decryption rejection. A missing executable or malformed input does not count as a successful negative access test. Offline recovery exercises the cryptographic boundary; it does not prove a running controller reconciled a Kubernetes Secret.[^sealed-secrets]

## Expected result and cleanup

Expect `mode: local-cryptography`, `status: passed` and 21 true checks. A failed assertion or unexpected command status fails the run. The runner captures command output rather than printing private keys, ciphertext or plaintext; its report contains no credentials.

All generated keys, certificates, plaintext and ciphertext are removed by temporary-directory cleanup, including after exceptions. A successful report also checks that the directory is absent. This is file removal, not a secure-erasure guarantee. The selected tools directory and optional report remain; remove only those paths after confirming they belong to this exercise. No Vault server, controller, Kubernetes object or cloud resource is created.

## Evidence and limits

Sources and release digests reviewed on 2026-12-17. All 21 checks passed locally on Windows with Python 3.13.17, SOPS 3.13.3, age-keygen 1.4.0, kubeseal 0.41.2 and OpenSSL 3.5.7; the [local report](../../../../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/local-evidence.json) records the result. The [Secret delivery workflow](../../../../.github/workflows/secret-delivery-lab.yml) adds Linux and Windows jobs using the same runner; read each revision's CI for its actual execution result.

These tests do not exercise KMS authorization, Flux, sealing-key renewal by a controller, Kubernetes RBAC, restored-cluster operation, or credential revocation at a real authority. No Vault authentication or lease behavior is inferred. The tutorial remains draft/unassigned.

## Related links

- [Runnable files](../../../../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/README.md)
- [SOPS and Sealed Secrets](gitops-secrets.md)
- [Vault on Kubernetes](vault.md)
- [Synthetic ESO delivery lab](secret-delivery-lab.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^sops-keys]: [SOPS key management](https://getsops.io/docs/usage/key-management/).
[^sops-integrity]: [SOPS selective encryption and integrity](https://getsops.io/docs/usage/common-operations/).
[^age-release]: [age 1.4.0](https://github.com/FiloSottile/age/releases/tag/v1.4.0).
[^sealed-secrets]: [Sealed Secrets 0.41.2](https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md).
[^sops-release]: [SOPS 3.13.3](https://github.com/getsops/sops/releases/tag/v3.13.3).
[^sealed-release]: [kubeseal 0.41.2](https://github.com/bitnami/sealed-secrets/releases/tag/v0.41.2).
