---
type: Explanation
title: cert-manager
description: Separate certificate issuance, private-key rotation, trust distribution and the certificate an application actually serves.
tags: [kubernetes, platform-tooling, certificates, tls]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: certificate-resource
  resource: https://cert-manager.io/docs/usage/certificate/
  title: Certificate issuance, Secret contents and consumer reload
- id: api-122
  resource: https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go
  title: cert-manager 1.22.0 Certificate API and conditions
- id: issuers
  resource: https://cert-manager.io/docs/concepts/issuer/
  title: Issuer and ClusterIssuer scope
- id: selfsigned
  resource: https://cert-manager.io/docs/configuration/selfsigned/
  title: SelfSigned issuer and trust limitations
- id: ca-issuer
  resource: https://cert-manager.io/docs/configuration/ca/
  title: CA issuer lifecycle and operator responsibilities
- id: rotation-change
  resource: https://cert-manager.io/docs/releases/release-notes/release-notes-1.18/
  title: Default private-key rotation change in 1.18
- id: trust
  resource: https://cert-manager.io/docs/trust/
  title: Distributing trust independently of serving certificates
- id: trust-manager
  resource: https://cert-manager.io/docs/trust/trust-manager/
  title: Trust bundle distribution with trust-manager
- id: ca-injector
  resource: https://cert-manager.io/docs/concepts/ca-injector/
  title: CA injection into Kubernetes API objects
- id: acme-config
  resource: https://cert-manager.io/docs/configuration/acme/
  title: ACME issuer accounts, challenges and staging examples
- id: acme-troubleshooting
  resource: https://cert-manager.io/docs/troubleshooting/acme/
  title: ACME Orders, Challenges and propagation
- id: secret-consumption
  resource: https://kubernetes.io/docs/concepts/configuration/secret/
  title: Kubernetes Secret volume update behavior
- id: controller-options
  resource: https://github.com/cert-manager/cert-manager/blob/v1.22.0/cmd/controller/app/options/options.go
  title: Versioned certificate Secret ownership flag
---

# cert-manager

cert-manager requests certificates from an issuer and keeps the resulting Kubernetes Secret up to date. It helps automate issuance and renewal; the application must still load the new certificate, and clients must trust its issuer. Treat those as separate responsibilities when designing TLS for a service.[^certificate-resource][^trust]

For example, these two resources describe a disposable self-signed certificate:

```yaml
apiVersion: cert-manager.io/v1
kind: Issuer
metadata:
  name: local-selfsigned
  namespace: cert-lab
spec:
  selfSigned: {}
---
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: demo
  namespace: cert-lab
spec:
  secretName: demo-tls
  subject:
    organizations: [Disposable certificate learning]
  dnsNames: [demo.test]
  duration: 24h
  renewBefore: 8h
  privateKey:
    rotationPolicy: Always
  issuerRef:
    name: local-selfsigned
    kind: Issuer
    group: cert-manager.io
```

What it does: requests a certificate for `demo.test` using the certificate's own key to sign it. The subject is deliberately nonempty. This does not create a publicly trusted certificate, a complete private CA, or a running HTTPS service. `duration` requests a lifetime; an issuer can return a different one. The example uses explicit renewal and rotation settings rather than relying on an old default.[^selfsigned][^api-122]

## Components and lifecycle

| Object or component | Responsibility |
| --- | --- |
| `Certificate` | Desired identities, issuer reference, key settings and target Secret. |
| `CertificateRequest` | A particular certificate-signing request handed to an issuer. |
| `Issuer` | Issuer configuration usable by Certificates in its own namespace. |
| `ClusterIssuer` | Cluster-scoped issuer configuration usable across namespaces. |
| ACME `Order` and `Challenge` | Additional resources for ACME issuance and domain validation. |
| Secret and consumer | Certificate/key delivery, followed by application adoption. |

A ClusterIssuer does not make its supporting Secrets cluster-scoped. Its credential or CA Secret belongs in the configured cluster resource namespace. Namespaced Issuers use supporting Secrets in their own namespace. Review issuer identity, API permissions and who may request certificates before exposing a shared issuer.[^issuers][^ca-issuer][^controller-options][^acme-troubleshooting]

```mermaid
flowchart LR
    C[Certificate] --> R[CertificateRequest]
    R --> I[Issuer integration]
    I --> S[Secret with certificate and key]
    S --> A[Application loads new material]
    T[Independently managed trust bundle] --> V[Client validates served identity]
    A --> V
```

What it does: distinguishes controller issuance from application reload and client trust. The resource workflow is asynchronous; an accepted manifest alone does not establish a successful TLS connection.[^certificate-resource][^trust]

The target normally contains `tls.crt` and `tls.key`. `tls.crt` includes the leaf and available intermediate chain; cert-manager intentionally omits the root. `ca.crt` is available only when the issuer supplies a known CA, so it is absent for ACME. Do not treat this optional entry as a universally available trust bundle.[^certificate-resource]

## Renewal and private-key rotation

The 1.22.0 API requests 90 days when `duration` is absent. Its normal renewal timing leaves one third of the actual issued lifetime remaining, unless a renewal setting changes it. `renewBefore` and `renewBeforePercentage` are alternatives, not fields to set together. The percentage option follows the actual lifetime when an issuer returns a shorter certificate. Read `status.notAfter` and `status.renewalTime` rather than calculating expiry from the requested value.[^api-122]

The `Always` rotation policy generates a new private key for reissuance. `Never` reuses an existing key. The default changed from `Never` to `Always` in 1.18; older examples and historical defaults can be misleading. This guide sets `Always` explicitly and checks the 1.22.0 API source. Changing rotation policy expresses intent; it is not evidence that a new certificate has already been issued.[^rotation-change][^api-122]

Automatic renewal can also be disabled or constrained by the 1.22 renewal policy/window settings. Inspect those settings during expiry diagnosis rather than assuming every Certificate follows the ordinary timer. Keep a separate alert for imminent expiry and failed issuance.[^api-122]

A regular Secret volume updates eventually, while a `subPath` mount does not receive automatic Secret updates. Even after files change, a server that loaded its TLS context only at startup may continue serving the previous certificate. Choose and test graceful reload or a controlled restart for that consumer.[^secret-consumption][^certificate-resource]

## Trust and CA lifecycle

| Choice | Suitable starting point | Extra responsibility |
| --- | --- | --- |
| SelfSigned | Disposable tests or bootstrapping a CA. | Distribute trust through an authenticated channel. |
| Built-in CA issuer | An existing private PKI with experienced operators. | Protect the CA key, plan rotation and operate revocation infrastructure where needed. |
| ACME | Issuance through an ACME authority. | Complete domain challenges, protect account/DNS credentials and start with the authority's staging server, as cert-manager's examples do. |

These are selection criteria based on the issuer documentation, not a production recommendation to run your own CA.[^selfsigned][^ca-issuer][^acme-config]

The CA issuer does not manage rotation of its configured CA certificate or ensure a leaf expires before that CA. Updating its CA Secret also does not automatically reissue existing leaves. Plan trust overlap, leaf reissuance and eventual removal of the old CA as separate tasks. The issuer does not generate or maintain CRLs or OCSP responses for you.[^ca-issuer]

Manage client trust separately from the serving Secret. Do not blindly mount its changing `ca.crt` as the only trust store. trust-manager can distribute bundles, but installing it does not prove each application's TLS implementation loaded the bundle. `cainjector` has a different role: injecting CA data into supported Kubernetes API objects; it is not general application trust distribution.[^trust][^trust-manager][^ca-injector]

## Disposable self-signed lab

The example requires an existing cert-manager 1.22.0 installation serving `cert-manager.io/v1`, a working webhook and an empty disposable `cert-lab` namespace in an explicitly selected cluster. Saving or schema-validating the YAML does not create those prerequisites. It does not need public DNS or a cloud account.[^selfsigned]

Continue with [renewal and recovery checks](certificate-renewal-and-recovery.md) to inspect initial issuance, trigger a scoped renewal and compare the certificate actually served. Those cluster procedures are documented acceptance work, not recorded execution evidence.

## Production and troubleshooting

For ACME, follow Certificate → CertificateRequest → Order → Challenge. Check the selected HTTP-01 solver route or DNS-01 TXT record and propagation; an unsuccessful challenge is not fixed by deleting unrelated Secrets. For other issuer types, Orders and Challenges may not exist.[^acme-troubleshooting]

A Ready Certificate with a failing client connection needs a different investigation: requested/served DNS names, chain, client trust, gateway routing and application reload. Read the [renewal guide](certificate-renewal-and-recovery.md) before treating `Ready=True` as proof that a particular renewal completed.[^api-122][^certificate-resource]

By default, deleting a Certificate leaves its Secret behind and stops renewal. Enabling `--enable-certificate-owner-ref` changes the ownership/deletion behavior. Inspect actual owner references before cleanup, and remove only the disposable namespace. Do not delete shared ClusterIssuers, CRDs or CA material as part of this example.[^certificate-resource][^controller-options]

## Evidence and limits

Official documentation and cert-manager 1.22.0 API/controller source reviewed on 2026-12-28. The two example objects were checked against that release's checksum-verified CRD schemas with kubeconform 0.8.0; this is static schema evidence only. No cert-manager installation, webhook, certificate issuance, renewal, key rotation, TLS handshake or cleanup was executed in a cluster for this review. The page remains draft/unassigned.

## Related links

- [Renewal and recovery checks](certificate-renewal-and-recovery.md)
- [Secret delivery and application adoption](secret-management.md)
- [Istio workload identity](../istio/workload-identity-and-mtls.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^certificate-resource]: [Certificate resource](https://cert-manager.io/docs/usage/certificate/).
[^api-122]: [1.22.0 Certificate API](https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go).
[^issuers]: [Issuer scope](https://cert-manager.io/docs/concepts/issuer/).
[^selfsigned]: [SelfSigned issuer](https://cert-manager.io/docs/configuration/selfsigned/).
[^ca-issuer]: [CA issuer responsibilities](https://cert-manager.io/docs/configuration/ca/).
[^rotation-change]: [1.18 rotation-policy change](https://cert-manager.io/docs/releases/release-notes/release-notes-1.18/).
[^trust]: [Trusting certificates](https://cert-manager.io/docs/trust/).
[^trust-manager]: [trust-manager](https://cert-manager.io/docs/trust/trust-manager/).
[^ca-injector]: [CA Injector](https://cert-manager.io/docs/concepts/ca-injector/).
[^acme-config]: [ACME issuer configuration](https://cert-manager.io/docs/configuration/acme/).
[^acme-troubleshooting]: [ACME troubleshooting](https://cert-manager.io/docs/troubleshooting/acme/).
[^secret-consumption]: [Kubernetes Secrets](https://kubernetes.io/docs/concepts/configuration/secret/).
[^controller-options]: [1.22.0 controller flags](https://github.com/cert-manager/cert-manager/blob/v1.22.0/cmd/controller/app/options/options.go).
