---
type: Explanation
title: SOPS and Sealed Secrets
description: Choose a Git encryption boundary and distinguish recipient changes, data-key rotation, sealing scope and credential recovery.
tags: [kubernetes, platform-tooling, gitops, secrets]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: sops-age
  resource: https://getsops.io/docs/usage/identities/age/
  title: SOPS age recipients and identity lookup
- id: sops-config
  resource: https://getsops.io/docs/usage/identities/config-file/
  title: SOPS creation rules and file matching
- id: sops-keys
  resource: https://getsops.io/docs/usage/key-management/
  title: SOPS updatekeys and data-key rotation
- id: sops-operations
  resource: https://getsops.io/docs/usage/common-operations/
  title: Selective encryption and integrity checks
- id: sops-age-source
  resource: https://github.com/getsops/sops/blob/v3.13.3/age/keysource.go
  title: SOPS 3.13.3 hybrid and classic age recipient parsing
- id: age-release
  resource: https://github.com/FiloSottile/age/releases/tag/v1.4.0
  title: age 1.4.0 default key format
- id: sealed-secrets
  resource: https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md
  title: Sealed Secrets 0.41.2 scopes, renewal and recovery
- id: flux-sops
  resource: https://fluxcd.io/flux/guides/mozilla-sops/
  title: Flux SOPS decryption integration
---

# SOPS and Sealed Secrets

SOPS and Sealed Secrets let you keep encrypted configuration in Git. SOPS decrypts files wherever an authorized identity is available; Sealed Secrets produces an object that a Kubernetes controller can turn into a Secret. Choose the decryption boundary and a recovery plan before encrypting real credentials.[^sops-age][^sealed-secrets]

For a synthetic Kubernetes Secret file, a SOPS configuration might contain:

```yaml
creation_rules:
  - path_regex: secret.*\.json$
    encrypted_regex: '^(data|stringData)$'
    age: REPLACE_WITH_YOUR_PUBLIC_AGE_RECIPIENT
```

What it does: selects Secret payload fields for encryption while leaving the resource name, namespace and other structure readable. Replace the placeholder with a real public recipient. The first matching creation rule wins, and matching uses the path relative to the configuration file. Creating rules does not rewrite files already encrypted for a different recipient.[^sops-config][^sops-operations][^sops-keys]

The [local encryption lab](gitops-encryption-lab.md) generates its own recipients, tests recovery and removes all synthetic private files. It needs no Kubernetes cluster.

## Choose the trust boundary

| Question | SOPS | Sealed Secrets |
| --- | --- | --- |
| Who encrypts? | A person or process with the recipients' public information or permitted KMS access. | A person or process using a trusted sealing certificate. |
| Who decrypts? | A process with a usable age identity or configured key-service access. | The target controller; an operator with a private-key backup can also recover offline. |
| What enters Git? | An encrypted document and SOPS metadata. | A SealedSecret object with encrypted payload fields. |
| What remains sensitive? | Decrypting identities, plaintext outputs and key-service permissions. | Controller private keys, backups and the resulting Kubernetes Secret. |
| Common integration | Flux kustomize-controller SOPS decryption. | A Sealed Secrets controller reconciling its custom resources. |

These boundaries follow the projects' documented workflows. Recommendation: select the model your team can restore and operate, rather than choosing merely because ciphertext can be committed.[^sops-age][^sealed-secrets][^flux-sops]

Encryption in Git does not keep a value encrypted after the authorized process decrypts it. Flux's SOPS flow applies decrypted Kubernetes resources; Sealed Secrets also produces ordinary Secrets. Continue with [Secret delivery and application adoption](secret-management.md) to review API access, files, environment values and reload.

## SOPS keys and file operations

Use a private working directory and synthetic inputs for this example. Set `SOPS_AGE_KEY_FILE` to the corresponding identity file; keep that file outside Git and CI artifacts. From a directory containing the configuration above and `secret.json`:

```bash
sops --config .sops.yaml encrypt secret.json > secret.enc.json
```

What it does: encrypts the selected values for the configured recipient. `--config` is a global option placed before the subcommand. The [runner](../../../../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/validate-encryption.py) checks this invocation with SOPS 3.13.3. Never redirect output over the plaintext input before confirming a successful result.

SOPS supports multiple age recipients and several identity lookup mechanisms, including `SOPS_AGE_KEY_FILE`, inline identities and an identity command. An unexpected ambient identity can make a recovery test appear to pass. Use an isolated environment when proving that a removed or missing key can no longer open the current file.[^sops-age]

| Operation | What changes | What it does not establish |
| --- | --- | --- |
| Change `.sops.yaml` | Desired recipients for matching operations. | Existing files have been updated. |
| `sops updatekeys --yes secret.enc.json` | The recipients wrapping the existing data key. | A fresh data key or changed application password. |
| `sops rotate --in-place secret.enc.json` | A new data key and reencrypted values. | Revocation of the password at its external authority. |
| Change the real credential and encrypt a new value | The secret application's value, when correctly propagated. | Old sessions ended or every consumer adopted it. |

The first three rows describe SOPS behavior; the last is a proposed operational procedure with separate acceptance tests.[^sops-keys]

After removing a recipient, rotate the data key as well. A holder of an old key may already know the previous data key, and old Git revisions remain available. Neither operation makes historical ciphertext unreadable to someone who kept a matching key. Treat suspected key compromise as possible exposure of the credentials protected by that key, then rotate those credentials at their authority.[^sops-keys][^sealed-secrets]

SOPS normally integrity-checks unencrypted values too; leaving metadata readable does not mean it may be edited outside SOPS without detection. Options such as `mac_only_encrypted` change that boundary. The lab uses the normal full integrity check and expects a namespace edit to be rejected.[^sops-operations]

## Sealed Secrets scope and key recovery

Use an explicit, trusted certificate when sealing offline:

```bash
kubeseal --cert controller-cert.pem --scope strict --format json < secret.json > secret.sealed.json
```

What it does: binds this payload to the input Secret's name and namespace using the supplied public certificate. This encrypts locally; it does not install a controller or check cluster readiness. Confirm where the certificate came from before using it for real data.[^sealed-secrets]

| Scope | Rename within namespace | Move to another namespace |
| --- | --- | --- |
| `strict` (default) | Rejected | Rejected |
| `namespace-wide` | Allowed | Rejected |
| `cluster-wide` | Allowed | Allowed |

These are cryptographic scope rules, not Kubernetes RBAC grants. A broader scope permits more ciphertext reuse; choose it only for a documented need. The local lab tests both permitted and rejected moves with actual `kubeseal` recovery.[^sealed-secrets]

In release 0.41.2, automatic sealing-key renewal defaults to 30 days and adds keys; it does not delete old keys or rotate application passwords. Refresh backups after renewal. Protect the full key set required by retained ciphertext. Re-encryption cannot undo disclosure from an already exposed key and historical ciphertext.[^sealed-secrets]

Recovery requires the private key, not just the public certificate. Test both offline decryption and, separately, restoring a controller into an isolated cluster. The local exercise covers the former with generated keys; controller restoration and Kubernetes Secret reconciliation remain open evidence.[^sealed-secrets]

## Flux integration and diagnosis

Flux SOPS decryption is configured on the Flux `Kustomization`, using `spec.decryption.provider: sops` and the appropriate key Secret or key-service identity. This is a Flux custom resource, distinct from a Kustomize `kustomization.yaml`. Ensure that the referenced key is available to the controller and protect the decryption identity.[^flux-sops]

Recommended diagnosis order:

1. Check that the input really is an encrypted SOPS document or SealedSecret, not merely base64.
2. For SOPS, check matching rules, recipient metadata, identity lookup and integrity errors.
3. For Sealed Secrets, check certificate provenance, scope, name/namespace and available private keys.
4. Check controller conditions without dumping plaintext, then check the target Secret.
5. Verify the application adopted the value and the previous credential has the intended authority-side behavior.

The first three steps follow the documented formats and failure boundaries; the last two are operational checks you must execute in your own environment.[^sops-age][^sops-config][^sops-operations][^sealed-secrets]

## Evidence and limits

Sources reviewed on 2026-12-17. The local Windows exercise passed 21 assertions with SOPS 3.13.3, age-keygen 1.4.0, kubeseal 0.41.2, Python 3.13.17 and OpenSSL 3.5.7; see its [report](../../../../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/local-evidence.json). age 1.4 defaults to hybrid ML-KEM-768/X25519 identities; SOPS 3.13.3 parsing supports that format, and the exercise uses it successfully. Check older decryptors before migrating existing recipients.[^age-release][^sops-age-source]

No Flux, KMS, Sealed Secrets controller, cluster restore or real credential authority was exercised. Private test keys are discarded after the run. There are no cluster resources to clean up. This guide remains draft/unassigned.

## Related links

- [Local encryption and recovery lab](gitops-encryption-lab.md)
- [Secret-management patterns](secret-management.md)
- [Vault on Kubernetes](vault.md)
- [GitOps security](../gitops-security-and-multitenancy.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^sops-age]: [SOPS age identities](https://getsops.io/docs/usage/identities/age/).
[^sops-config]: [SOPS creation rules](https://getsops.io/docs/usage/identities/config-file/).
[^sops-keys]: [SOPS key management](https://getsops.io/docs/usage/key-management/).
[^sops-operations]: [SOPS selective encryption and integrity](https://getsops.io/docs/usage/common-operations/).
[^sops-age-source]: [Versioned age parsing](https://github.com/getsops/sops/blob/v3.13.3/age/keysource.go).
[^age-release]: [age 1.4.0 release](https://github.com/FiloSottile/age/releases/tag/v1.4.0).
[^sealed-secrets]: [Sealed Secrets 0.41.2](https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md).
[^flux-sops]: [Flux SOPS integration](https://fluxcd.io/flux/guides/mozilla-sops/).
