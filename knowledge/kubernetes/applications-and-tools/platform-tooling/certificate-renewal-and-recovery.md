---
type: How-to Guide
title: Renew and diagnose cert-manager certificates
description: Trace issuance, distinguish a completed renewal from an old Ready condition, and verify application adoption before cleanup.
tags: [kubernetes, platform-tooling, certificates, troubleshooting]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: cmctl
  resource: https://cert-manager.io/docs/reference/cmctl/
  title: Scoped renewal and certificate status commands
- id: cmctl-release
  resource: https://github.com/cert-manager/cmctl/releases/tag/v2.7.0
  title: cmctl 2.7.0 release
- id: api-122
  resource: https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go
  title: Certificate revision and Ready condition definitions
- id: troubleshooting
  resource: https://cert-manager.io/docs/troubleshooting/
  title: Follow the certificate request and issuer
- id: acme
  resource: https://cert-manager.io/docs/troubleshooting/acme/
  title: Diagnose ACME Orders and Challenges
- id: certificate
  resource: https://cert-manager.io/docs/usage/certificate/
  title: Consumer reload and Secret cleanup behavior
- id: ca
  resource: https://cert-manager.io/docs/configuration/ca/
  title: CA renewal and leaf reissuance limitations
- id: kubectl-get
  resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/
  title: Read resource status and watch changes
---

# Renew and diagnose cert-manager certificates

Start by finding which step failed: issuer readiness, certificate issuance, Secret update, application reload or client trust. Renew only the intended Certificate after recording a baseline. A valid certificate already in the Secret can remain usable while another issuance is pending.[^api-122][^troubleshooting]

For the disposable `cert-lab/demo` example in the [cert-manager explanation](cert-manager.md), select your intended kubeconfig context in `LAB_CONTEXT`, then inspect its status:

```bash
: "${LAB_CONTEXT:?Set LAB_CONTEXT to the intended disposable cluster context}"
cmctl --context "$LAB_CONTEXT" status certificate demo -n cert-lab
```

What it does: refuses an unset/empty context variable, then reads the Certificate and related issuance resources in that context and namespace. Use the same Bash session for the following commands. This is diagnostic output, not proof of a successful HTTPS connection. Redact internal names and account details before sharing it.[^cmctl]

## Prepare a bounded check

Use a disposable cluster with cert-manager 1.22.0 already installed, its v1 API/webhook working, and cmctl 2.7.0. The sample Issuer and Certificate must exist in the dedicated namespace. Do not reuse a shared namespace or an unknown context for these instructions. No installation or cluster execution is included in this page's evidence.[^api-122][^cmctl-release]

Before a renewal, record these fields:

```bash
kubectl --context "$LAB_CONTEXT" -n cert-lab get certificate demo -o custom-columns='NAME:.metadata.name,REVISION:.status.revision,NOT-AFTER:.status.notAfter,RENEWAL:.status.renewalTime'
kubectl --context "$LAB_CONTEXT" -n cert-lab get issuer local-selfsigned
kubectl --context "$LAB_CONTEXT" -n cert-lab get secret demo-tls -o jsonpath='{.type}{"\n"}'
```

What it does: records the certificate revision and validity/renewal timestamps, checks the issuer, and prints only the target Secret's type. For initial issuance, expect an eventual Ready issuer and Certificate and a `kubernetes.io/tls` Secret. These are expected results to verify, not observations from an executed run.[^api-122][^kubectl-get]

Also record the certificate serial or fingerprint currently served by the application, using that client's authenticated TLS inspection method. If no server consumes the Secret, you can test issuance only; do not report application adoption or client trust as passed.

## Trigger one renewal and observe a new revision

This changes controller state and can result in new key material. Use it only after checking the exact context, Certificate and consumer reload plan:

```bash
: "${LAB_CONTEXT:?Set LAB_CONTEXT to the intended disposable cluster context}"
cmctl --context "$LAB_CONTEXT" renew demo -n cert-lab
kubectl --context "$LAB_CONTEXT" -n cert-lab get certificate demo -w
```

What it does: requests renewal for this one Certificate and watches subsequent status changes. Stop the watch with Ctrl+C. It does not synchronously finish issuance, restart your application or revoke an earlier certificate.[^cmctl][^certificate]

Require a revision later than the recorded baseline, an updated target certificate and a successful current issuance. Inspect `Issuing`, `Ready`, conditions/events and the relevant CertificateRequest together. Operational inference from the API definition: do not use only `kubectl wait --for=condition=Ready` as a renewal-completion test. Ready describes usable existing keypair data, so it does not by itself identify completion of this particular reissuance; compare the revision too.[^api-122]

With `rotationPolicy: Always`, verify that the replacement has the intended key as well as a new certificate. Compare public-key fingerprints through approved tooling; avoid dumping `tls.key`, full Secret YAML or private keys into logs. Do not delete the Secret merely to force routine renewal; use the scoped renewal command.[^certificate]

## Follow the failing resource

| Symptom | Inspect | Acceptance before moving on |
| --- | --- | --- |
| Issuer not Ready | Its condition, referenced Secret location and issuer configuration. | Issuer becomes Ready with the intended identity and permissions. |
| Certificate pending | Certificate events, CertificateRequest approval/denial and issuer response. | A request for the intended issuance succeeds. |
| ACME request pending | Order, Challenge, solver route/TXT record and propagation checks. | The actual challenge succeeds; do not assume DNS visibility or HTTP reachability. |
| New revision, old served certificate | Target Secret, mount behavior and application's TLS reload/restart mechanism. | A new connection serves the replacement fingerprint and expected DNS identity. |
| Correct replacement, untrusted client | Intermediate chain and independently managed client trust store. | The intended client validates hostname and chain without disabling TLS verification. |

The first three rows follow cert-manager's troubleshooting flow. The last two are proposed service-level acceptance tests: controller status alone cannot establish them.[^troubleshooting][^acme][^certificate]

For a scoped resource view:

```bash
kubectl --context "$LAB_CONTEXT" -n cert-lab describe certificate demo
kubectl --context "$LAB_CONTEXT" -n cert-lab get certificaterequest
```

What it does: reads Certificate conditions/events and lists requests to identify the relevant one. Use that actual request name for further inspection; avoid assuming the oldest listed request belongs to the current revision. ACME Orders/Challenges are additional resources only for ACME issuance.[^troubleshooting]

## Recover without confusing replacement and revocation

Recommendation: restore issuer access or controller health first, then verify a successful replacement and application adoption. Preserve a still-valid serving certificate while diagnosing unless the incident response requires immediate removal. A Secret update is a delivery event, not an authority-side revocation test.

For a private CA, check expiry across the chain. Updating the CA Secret does not automatically reissue existing leaves, and the CA issuer can issue leaves whose validity extends past that CA. Plan trust overlap and explicit leaf reissuance instead of assuming a CA Secret replacement completes recovery.[^ca]

Record the final revision, validity, served fingerprint and positive/negative client tests. Recommended negative cases are a wrong DNS name and an untrusted CA; do not replace these with `--insecure` success. State clearly which acceptance checks were not run.

## Cleanup

Inspect ownership before removing the Certificate: by default its Secret remains, while `--enable-certificate-owner-ref` can make it subject to garbage collection. Delete the namespace only if it was created solely for this disposable exercise. Shared issuers, CA Secrets, cert-manager installation resources and CRDs are outside cleanup scope.[^certificate]

## Evidence and limits

Official sources reviewed on 2026-12-28. cmctl 2.7.0's checksum-verified Windows executable was used for client-version and `renew`/`status certificate` help checks only, including context and namespace flags. The example controller/API baseline is cert-manager 1.22.0. No cluster login, status query, renewal, application reload, positive/negative TLS test, revocation or cleanup was executed for this guide. It remains draft/unassigned.

## Related links

- [cert-manager fundamentals and schema-checked example](cert-manager.md)
- [Secret delivery and adoption](secret-management.md)
- [Secrets Store CSI Driver mount behavior](secrets-store-csi-driver.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^cmctl]: [cmctl commands](https://cert-manager.io/docs/reference/cmctl/).
[^cmctl-release]: [cmctl 2.7.0](https://github.com/cert-manager/cmctl/releases/tag/v2.7.0).
[^api-122]: [1.22.0 Certificate API](https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go).
[^troubleshooting]: [Certificate troubleshooting](https://cert-manager.io/docs/troubleshooting/).
[^acme]: [ACME troubleshooting](https://cert-manager.io/docs/troubleshooting/acme/).
[^certificate]: [Issuance, reload and cleanup](https://cert-manager.io/docs/usage/certificate/).
[^ca]: [CA issuer limitations](https://cert-manager.io/docs/configuration/ca/).
[^kubectl-get]: [kubectl get](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_get/).
