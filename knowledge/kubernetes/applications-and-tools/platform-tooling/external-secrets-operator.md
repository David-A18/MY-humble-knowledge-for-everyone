---
type: Explanation
title: External Secrets Operator
description: Understand ESO refresh policies, source-read failures and the independent ownership/deletion controls.
tags: [kubernetes, platform-tooling, secrets]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: externalsecret-api
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/api/externalsecret.md
  title: ESO 2.15.0 ExternalSecret API
- id: lifecycle
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md
  title: ESO 2.15.0 lifecycle policies
- id: secretstore
  resource: https://external-secrets.io/latest/api/secretstore/
  title: SecretStore scope and provider configuration
- id: fake-provider
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/provider/fake.md
  title: ESO 2.15.0 fake testing provider
- id: aws-provider
  resource: https://external-secrets.io/latest/provider/aws-secrets-manager/
  title: ESO AWS Secrets Manager provider
---

# External Secrets Operator

External Secrets Operator (ESO) copies values from a configured provider into Kubernetes Secrets. Applications then consume the target Secret through ordinary Kubernetes mechanisms. ESO refresh behavior and application reload behavior are separate concerns.[^externalsecret-api]

For example, an already configured provider can feed a target Secret:

```yaml
apiVersion: external-secrets.io/v1
kind: ExternalSecret
metadata:
  name: app-credentials
  namespace: demo
spec:
  refreshPolicy: Periodic
  refreshInterval: 1h
  secretStoreRef:
    name: aws-secrets
    kind: SecretStore
  target:
    name: app-credentials
    creationPolicy: Owner
    deletionPolicy: Retain
  data:
    - secretKey: password
      remoteRef:
        key: demo/database
        property: password
```

What it does: requests a JSON property from AWS Secrets Manager through an existing ready `aws-secrets` store. It does not install ESO, create the store or grant provider access. This example targets the reviewed v1 API; the [synthetic lab](secret-delivery-lab.md) uses a scalar fake value instead of testing AWS property extraction.[^externalsecret-api][^aws-provider]

## Components and identities

The ExternalSecret selects the data and target. A namespaced `SecretStore`, or a cluster-scoped `ClusterSecretStore`, configures provider access. The controller performs reconciliation and writes the Kubernetes Secret. The application's own service account does not automatically become the identity used to read the external provider.[^secretstore]

Review the store's actual authentication mode. For AWS, that can involve controller credentials or a referenced service account and a permitted role, depending on configuration. Constrain the external resource permissions and any required KMS access; creating a Store object alone establishes neither.[^aws-provider]

A namespaced Store scopes its Kubernetes reference but does not reduce a broadly permitted underlying provider identity. Keep tenancy controls, controller permissions and provider authorization in the same design review.

## Three refresh policies

| Policy | Source update behavior | Practical use |
| --- | --- | --- |
| `Periodic` | Refreshes on the configured positive interval; this is the default policy. | Pull changed upstream values regularly. |
| `OnChange` | Reconciles changes to the ExternalSecret rather than polling the source on the interval. | Use an explicit configuration/metadata trigger. |
| `CreatedOnce` | Performs an initial sync for an ExternalSecret object; it is not an immutable-data guarantee. | Review bootstrap credentials and target lifecycle carefully. |

The pinned API documentation also describes zero-interval behavior and target changes/deletion. In particular, recreating the ExternalSecret resets its sync state; immutable-target settings and ownership need separate consideration. Do not interpret the word “once” as protection against every future rewrite.[^externalsecret-api]

The lab checks a bounded source-change observation for OnChange and CreatedOnce, an OnChange annotation trigger, and recreation of a deleted CreatedOnce target with Owner policy. Those observations cover that pinned combination, not every creation/refresh-policy permutation.

## Creation and deletion are independent controls

| Setting | Meaning to review |
| --- | --- |
| `creationPolicy: Owner` | Creates/updates the target with an owner reference, making it eligible for garbage collection with the ExternalSecret. |
| `creationPolicy: Orphan` | Does not set that owner reference; the target can survive deletion of the ExternalSecret. |
| `creationPolicy: Merge` | Expects an existing target and manages selected keys rather than creating it. |
| `deletionPolicy: Retain` | Keeps the target on source-side deletion/read failure according to the provider/lifecycle rules; it does not cancel Kubernetes owner-reference garbage collection. |

Some creation/deletion combinations are invalid. Review the installed release's lifecycle matrix instead of guessing that policies with similar names have the same effect.[^lifecycle]

The synthetic lab deliberately combines Owner and Retain: a missing provider key leaves the last target available, while deleting the owning ExternalSecret removes that target. Orphan deletion is exercised separately. No real provider credential is revoked in these tests.

## Diagnose each stage

```bash
kubectl get externalsecret app-credentials -n demo
kubectl describe externalsecret app-credentials -n demo
kubectl get secretstore aws-secrets -n demo
```

What it does: inspects the delivery objects and their conditions for an authorized namespace. Treat descriptions/events as sensitive diagnostics even though these commands do not decode Secret data.

Use the observed condition and reason to select the next investigation:

| Observation | Investigate |
| --- | --- |
| Store not ready | Provider endpoint, authentication and store configuration. |
| ExternalSecret not ready | Key/property/version, provider permissions, fetch errors or target ownership conflicts. |
| Target updates but application is stale | Environment variables, `subPath`, file caching or the application's reload procedure. |
| Application works while ESO fails | Last delivered value may still be usable; current application health is not proof of fresh synchronization. |

A controller outage also separates existing values from new deliveries. Check controller availability and reconciliation freshness as well as workload health. Avoid printing values into incident logs, manifests or support tickets.

## Production selection and cleanup

Choose ESO when applications need Kubernetes Secret references and copying the value into the API store is acceptable. Include Secret encryption/access policy, controller upgrades, schema compatibility and target recovery in the operational cost. Use [CSI files](secrets-store-csi-driver.md) or direct retrieval when the delivery contract requires a different storage boundary.

Before removing a configuration, review both target ownership and source-side deletion policy. Inventory any orphaned targets and decide who may update or remove them; stopping reconciliation does not revoke a credential in the upstream service.

## Evidence and limits

Official references reviewed on 2026-12-14, with API/lifecycle/fake-provider sources pinned to ESO 2.15.0. The fake provider is explicitly a static testing implementation and does not implement AWS IAM, KMS access, provider outages or JSON-property extraction.[^fake-provider]

See the [lab evidence](secret-delivery-lab.md#evidence-and-limits) for executed versus pending checks. Real AWS access and production tenancy controls remain unexecuted. This page remains draft with no assigned human reviewer.

## Related links

- [Secret-management patterns](secret-management.md)
- [Synthetic delivery lab](secret-delivery-lab.md)
- [Secrets Store CSI Driver](secrets-store-csi-driver.md)
- [EKS workload identity](../../../cross-topic-guides/eks-workload-identity.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^externalsecret-api]: [ESO 2.15.0 ExternalSecret API](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/api/externalsecret.md).
[^lifecycle]: [ESO 2.15.0 lifecycle policies](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md).
[^secretstore]: [SecretStore scope and provider configuration](https://external-secrets.io/latest/api/secretstore/).
[^fake-provider]: [ESO 2.15.0 fake testing provider](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/provider/fake.md).
[^aws-provider]: [ESO AWS Secrets Manager provider](https://external-secrets.io/latest/provider/aws-secrets-manager/).
