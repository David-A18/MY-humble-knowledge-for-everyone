---
type: Explanation
title: Kubernetes secret-management patterns
description: Choose a secret delivery pattern and define what successful rotation means for the application.
tags: [kubernetes, platform-tooling, secrets]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: secret-good-practices
  resource: https://kubernetes.io/docs/concepts/security/secrets-good-practices/
  title: Kubernetes Secret security practices
- id: secrets-and-mounted-volumes
  resource: https://kubernetes.io/docs/concepts/configuration/secret/
  title: Kubernetes Secret consumption and updates
- id: eso-lifecycle
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md
  title: ESO 2.15.0 ownership and refresh lifecycle
- id: csi-sync
  resource: https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/sync-as-kubernetes-secret.md
  title: CSI 1.6.2 optional Secret synchronization
---

# Kubernetes secret-management patterns

A secret-management design must explain where the value lives, who can retrieve it, how the Pod receives it, and how the application adopts a change. Installing a secret controller answers only part of that workflow. A successful update to a Kubernetes Secret does not prove that the application is using the new credential.

For an existing Secret, inspect its metadata before considering its contents:

```bash
kubectl get secret app-credentials -n demo -o jsonpath='{.metadata.resourceVersion}{"\n"}'
```

What it does: reads the API object's revision without printing or decoding its data. Replace the example name and namespace with an authorized workload. A new revision is useful evidence of an API update, but can also reflect metadata changes.

## Separate the responsibilities

| Responsibility | Question to answer |
| --- | --- |
| Source of truth | Which system owns the original credential and its lifecycle? |
| Retrieval identity | Which controller, node plugin or application identity may read it? |
| Delivery | Does the Pod consume an API Secret, a mounted file or an SDK response? |
| Application adoption | Does the process reread a file, renew a lease or need a restart? |
| Revocation and recovery | How is the old credential rejected, and how is access restored after failure? |

A Kubernetes Secret is an API object. Base64 is reversible encoding, not encryption. Configure storage encryption and restrict API access rather than treating an encoded manifest as safe to commit. Users able to create Pods in a namespace may be able to consume its Secrets even without a direct API read permission.[^secret-good-practices]

## Choose the application contract

| Pattern | Good starting requirement | Consequence to review |
| --- | --- | --- |
| [ESO synchronization](external-secrets-operator.md) | The application already uses Kubernetes Secret references. | The value is copied into the API store; define refresh and target ownership. |
| [Secrets Store CSI files](secrets-store-csi-driver.md) | The application can read files from a mounted volume. | Driver/provider availability and application file reload are part of delivery. |
| CSI with optional Secret sync | Both a CSI mount and Secret references are needed. | The synchronized Secret follows consuming Pod mounts; it is not an independent store. |
| Direct application retrieval | The application should own retrieval and renewal. | Implement authentication, retry, caching and reload in the application. |

ESO's target lifecycle and CSI's mount-triggered synchronization differ. In the reviewed CSI release, merely creating a `SecretProviderClass` does not create the optional Secret; a consuming Pod must mount it, and deletion of all consuming Pods also deletes that synchronized Secret.[^eso-lifecycle][^csi-sync]

These are selection criteria, not popularity measurements. For leased credentials or encrypted Git configuration, continue with the existing [Vault](vault.md) and [SOPS/Sealed Secrets](gitops-secrets.md) guides.

## Delivery is not automatic application reload

| Consumption | What an upstream change means |
| --- | --- |
| Environment variable from a Secret | The running container keeps the value captured at startup. |
| Normal Secret volume | The mounted content updates eventually; the application must reread it. |
| A Secret key mounted with `subPath` | That mount does not receive automatic Secret updates. |

Secret volume updates have propagation delay. Design a bounded observation and recovery procedure rather than assuming a Secret write and application change happen together.[^secrets-and-mounted-volumes]

The [synthetic delivery lab](secret-delivery-lab.md) separates controller readiness, API values, mounted files, environment variables, `subPath`, application acceptance and intentional restarts. Its fake source is useful for controller behavior; it cannot prove real-store IAM permissions or credential revocation.

## Define a rotation acceptance test

Recommended evidence for an authorized rotation:

1. Record the relevant source version and expected overlap window without logging credentials.
2. Confirm successful reconciliation or mount refresh, not just resource creation.
3. Confirm that the intended application instance consumes the changed value.
4. Exercise a real dependency operation using the new credential.
5. Revoke the old credential according to the provider's procedure and verify rejection.
6. Record failure handling and recovery, including whether a restart was needed.

The last two steps require the real credential authority and dependency. A synthetic HTTP acceptance check is an educational example, not a provider revocation test.

## Diagnose and recover without exposing values

Check delivery-stage metadata and application health separately. A healthy application can continue using an old value while reconciliation is failing. Conversely, a Ready controller can deliver a new Secret while a container's environment remains stale.

For ESO, start with ExternalSecret and store conditions. For CSI, inspect Pod mount events and `SecretProviderClassPodStatus`. Restrict access to diagnostics: provider identifiers, event messages and versions can still be sensitive even when values are not printed.

Keep controller identity and application access separate in the review. A namespaced configuration object is not proof of least-privilege provider authorization. Include API access, Pod creation rights, node access, backups and any synchronized copies in the exposure model.[^secret-good-practices]

## Evidence and limits

Official references reviewed on 2026-12-14. This selection guidance links ESO 2.15.0 and CSI Driver 1.6.2 lifecycle documentation. The [lab evidence](secret-delivery-lab.md#evidence-and-limits) distinguishes local rendering from actual controller execution.

No real secret store, cloud authorization, leased credential or revocation procedure was exercised while authoring this page. The examples use synthetic data. Draft status and unassigned human ownership are retained.

## Related links

- [External Secrets Operator](external-secrets-operator.md)
- [Secrets Store CSI Driver](secrets-store-csi-driver.md)
- [Synthetic delivery lab](secret-delivery-lab.md)
- [EKS workload identity](../../../cross-topic-guides/eks-workload-identity.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^secret-good-practices]: [Kubernetes Secret security practices](https://kubernetes.io/docs/concepts/security/secrets-good-practices/).
[^secrets-and-mounted-volumes]: [Kubernetes Secret consumption and updates](https://kubernetes.io/docs/concepts/configuration/secret/).
[^eso-lifecycle]: [ESO 2.15.0 ownership and refresh lifecycle](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md).
[^csi-sync]: [CSI 1.6.2 optional Secret synchronization](https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/sync-as-kubernetes-secret.md).
