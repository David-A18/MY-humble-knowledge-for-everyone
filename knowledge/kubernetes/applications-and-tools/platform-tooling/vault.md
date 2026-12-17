---
type: Explanation
title: Vault on Kubernetes
description: Choose a Vault delivery integration and trace workload authentication, policies, renewal and recovery responsibilities.
tags: [kubernetes, platform-tooling, secrets, vault]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: kubernetes-auth
  resource: https://developer.hashicorp.com/vault/docs/auth/kubernetes
  title: Vault Kubernetes authentication and reviewer token strategies
- id: kubernetes-api
  resource: https://developer.hashicorp.com/vault/api-docs/auth/kubernetes
  title: Kubernetes auth configuration, roles and login API
- id: kubernetes-jwt
  resource: https://developer.hashicorp.com/vault/docs/auth/jwt/oidc-providers/kubernetes
  title: Kubernetes identity with Vault JWT authentication
- id: integrations
  resource: https://developer.hashicorp.com/vault/docs/deploy/kubernetes/comparisons
  title: Vault Kubernetes integration comparison
- id: vault-policies
  resource: https://developer.hashicorp.com/vault/docs/concepts/policies
  title: Vault policies and path capabilities
- id: kv-v2
  resource: https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2
  title: Versioned static secrets with KV v2
- id: kv-api
  resource: https://developer.hashicorp.com/vault/api-docs/secret/kv/kv-v2
  title: KV v2 API paths and operations
- id: leases
  resource: https://developer.hashicorp.com/vault/docs/concepts/lease
  title: Dynamic secret leases, renewal and revocation
- id: hardening
  resource: https://developer.hashicorp.com/vault/docs/concepts/production-hardening
  title: Production hardening and operating responsibilities
- id: dev-server
  resource: https://developer.hashicorp.com/vault/docs/concepts/dev-server
  title: Vault development server limitations
---

# Vault on Kubernetes

Vault is a service that checks who a client is and what secrets it may use. A Kubernetes workload can authenticate with its service-account identity, then read a stored value or request a generated credential. Choose Vault when those authentication, policy and credential-lifecycle capabilities justify operating another security service.[^kubernetes-auth][^vault-policies][^kv-v2][^leases]

For example, a policy for one application can allow exactly one KV v2 read:

```hcl
path "kv/data/demo/database" {
  capabilities = ["read"]
}
```

What it does: permits reading the latest stored value at that API path when the KV v2 engine is mounted at `kv/`. It grants neither writes nor listing. The CLI's convenient `kv get` path differs from the HTTP API's `data/` path; KV v1 has a different layout. Existing policies on the same token also affect effective access, and an explicit deny takes precedence.[^vault-policies][^kv-api]

## Follow one workload request

```mermaid
sequenceDiagram
    participant W as Workload or delivery client
    participant V as Vault Kubernetes auth
    participant K as Kubernetes TokenReview API
    participant E as Vault secrets engine
    W->>V: Login with service-account JWT and Vault role
    V->>K: Review JWT using configured reviewer identity
    K-->>V: Authenticated identity and audience result
    V-->>W: Vault token with policies and lifetime
    W->>E: Read permitted path using Vault token
    E-->>W: Static value or generated credential and lease
```

What it does: separates the Kubernetes identity used at login, Vault's ability to review it, and the Vault token used for subsequent secret requests. Kubernetes RBAC and Vault policies are separate authorization systems.[^kubernetes-auth][^kubernetes-api][^vault-policies]

A **Vault role** binds permitted service-account names and namespaces to Vault token policies and lifetime settings. It is not a Kubernetes Role or an AWS IAM role. Set an intended token audience on the workload token and the Vault role; verify they match. A valid JWT does not give every workload permission to use every role.[^kubernetes-api]

There are three important identity paths:

| Approach | How login is checked | Operational responsibility |
| --- | --- | --- |
| Vault's local reviewer token | In-cluster Vault uses its own mounted token to call TokenReview. | Give the Vault identity reviewer permissions and maintain API connectivity and trusted CA configuration. |
| Workload token as reviewer | Vault uses the login JWT to call TokenReview. | Each client identity needs reviewer permissions; this broadens the workload's API responsibilities. |
| JWT/OIDC auth instead | Vault verifies the signed JWT using the issuer's public keys, without TokenReview. | Configure issuer, audience and subject restrictions; early Kubernetes token revocation is not checked through TokenReview. |

The local-token reread behavior requires Vault 1.9.3 or later. Copying one short-lived reviewer token into configuration can cause future logins to fail when it expires. Do not copy a long-lived token recipe without reviewing its risk. Historical auth mounts can also retain older issuer-validation settings; inspect the actual mount rather than assuming a new-install default.[^kubernetes-auth][^kubernetes-jwt]

## Choose how the application receives values

| Integration | Delivery model | Consider before choosing |
| --- | --- | --- |
| Vault Agent Injector | A webhook adds Agent containers; templates render files into a shared memory volume. | Per-Pod components, template/reload behavior and new-Pod dependence on Vault. |
| Vault Secrets Store CSI provider | A provider works with the separate Secrets Store CSI Driver to mount files. | Node components, driver/provider support, mount availability and rotation configuration. |
| Vault Secrets Operator, Secret synchronization | A controller reconciles Vault values into Kubernetes Secrets. | Secret API/RBAC exposure, controller identity, reconciliation and consumer adoption. |

These are delivery choices, not replacements for Vault server availability or application renewal handling. The current comparison also describes a separate Vault Secrets Operator CSI option that requires Vault Enterprise; do not confuse it with the vendor-neutral CSI Driver/provider combination. Review the chosen integration's edition and release requirements before installation.[^integrations]

[External Secrets Operator](external-secrets-operator.md) is another store-to-Secret delivery choice. Use the [selection guide](secret-management.md) to compare where plaintext exists, who retrieves it and how the application adopts updates. Recommendation: assign one reconciler to each target Secret rather than letting multiple controllers compete to own it.

## Static values and dynamic credentials have different lifetimes

KV v2 stores versions of static values. Writing another version, deleting one or destroying its stored content does not itself change a password in an external database. A Vault login token expiring is also different from an upstream credential expiring.[^kv-v2][^kv-api][^leases]

Dynamic engines issue credentials with leases. A lease records a time to live (TTL) and whether renewal is possible. Renewal is a request, and the returned lifetime can differ from the requested extension. If renewal is no longer permitted, the application needs a replacement credential. Backend revocation can fail, so observe revocation errors and verify the external authority's result instead of treating a local file removal as proof.[^leases]

Recommended application contract:

1. Receive and validate a replacement before the current credential expires.
2. Replace connection-pool credentials and test a new connection.
3. Handle existing sessions according to the database or service's behavior.
4. Exercise denied renewal, Vault outage and upstream revocation separately.

These are proposed acceptance tests, not execution evidence. A successful Vault read proves neither connection-pool adoption nor termination of already authenticated upstream sessions.

## Diagnose the failing boundary

| Symptom | Inspect first | Useful next test |
| --- | --- | --- |
| Login fails for every Pod | Vault health/TLS, Kubernetes API reachability, reviewer expiry and reviewer RBAC. | Confirm TokenReview authority using the configured reviewer identity. |
| One workload cannot log in | Service-account name/namespace, Vault role and audience. | Compare an intended identity with a different namespace or account. |
| Login works, read is denied | Token policies, engine mount and exact API path. | Compare the permitted path with a sibling path that must remain denied. |
| Files change but application fails later | Lease state, replacement delivery and consumer reload. | Make a new upstream request using the replacement, then test the superseded value. |
| A restored server cannot serve requests | Seal/unseal dependencies, storage recovery, authentication and policy state. | Follow an approved recovery runbook and validate service behavior end to end. |

The first three rows follow the auth and policy boundaries; renewal diagnosis follows the lease boundary. Inspect metadata and redacted conditions rather than printing JWTs, Vault tokens or returned secrets into logs.[^kubernetes-api][^vault-policies][^leases][^hardening]

## Operating and recovering Vault

Before adopting Vault, assign responsibility for TLS, upgrades, storage, high availability, unseal or auto-unseal dependencies, audit devices and tested backups. Recommendation: separate recovery material from the storage backup, and protect both. A development server is an educational environment, not evidence of production readiness. Avoid sharing a root token with workloads; grant narrowly scoped policies to workload identities.[^hardening][^vault-policies][^dev-server]

Recommended rollout: start with a synthetic value and a dedicated workload, prove allowed and denied access, then test delivery and application adoption during a bounded outage. Document who can restore the service and who can revoke the actual credential. There is no cleanup command here because this explanation creates no Vault server, auth mount or Kubernetes resource.

## Evidence and limits

Official Vault documentation and API pages reviewed on 2026-12-17. Their current navigation identifies the v2.x documentation series; the historical 1.9.3 reviewer-token threshold is stated explicitly above. Integration capabilities and editions must be checked against the installed server, auth plugin, Agent/operator and CSI releases. This page does not pin an installation or claim that a Vault server, TokenReview request, lease renewal, upstream revocation or recovery drill was executed. It remains draft/unassigned.

## Related links

- [Secret-management patterns](secret-management.md)
- [Secrets Store CSI Driver](secrets-store-csi-driver.md)
- [GitOps encryption and key recovery](gitops-secrets.md)
- [Synthetic ESO delivery lab](secret-delivery-lab.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^kubernetes-auth]: [Kubernetes authentication](https://developer.hashicorp.com/vault/docs/auth/kubernetes).
[^kubernetes-api]: [Kubernetes auth API](https://developer.hashicorp.com/vault/api-docs/auth/kubernetes).
[^kubernetes-jwt]: [Kubernetes as an OIDC issuer for Vault](https://developer.hashicorp.com/vault/docs/auth/jwt/oidc-providers/kubernetes).
[^integrations]: [Kubernetes integrations comparison](https://developer.hashicorp.com/vault/docs/deploy/kubernetes/comparisons).
[^vault-policies]: [Vault policies](https://developer.hashicorp.com/vault/docs/concepts/policies).
[^kv-v2]: [KV v2](https://developer.hashicorp.com/vault/docs/secrets/kv/kv-v2).
[^kv-api]: [KV v2 API](https://developer.hashicorp.com/vault/api-docs/secret/kv/kv-v2).
[^leases]: [Leases, renewal and revocation](https://developer.hashicorp.com/vault/docs/concepts/lease).
[^hardening]: [Production hardening](https://developer.hashicorp.com/vault/docs/concepts/production-hardening).
[^dev-server]: [Development server limitations](https://developer.hashicorp.com/vault/docs/concepts/dev-server).
