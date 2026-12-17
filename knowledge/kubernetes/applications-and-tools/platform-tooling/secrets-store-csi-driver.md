---
type: Explanation
title: Secrets Store CSI Driver
description: Understand file delivery, optional Secret synchronization and application reload boundaries.
tags: [kubernetes, platform-tooling, secrets, csi]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: driver-concepts
  resource: https://secrets-store-csi-driver.sigs.k8s.io/concepts.html
  title: Driver architecture and SecretProviderClass
- id: rotation
  resource: https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/secret-auto-rotation.md
  title: CSI Driver 1.6.2 rotation documentation
- id: rotation-flags
  resource: https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/cmd/secrets-store-csi-driver/main.go
  title: CSI Driver 1.6.2 runtime flags
- id: sync
  resource: https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/sync-as-kubernetes-secret.md
  title: CSI Driver 1.6.2 optional Secret sync
- id: providers
  resource: https://secrets-store-csi-driver.sigs.k8s.io/providers
  title: Provider interface and supported features
- id: best-practices
  resource: https://secrets-store-csi-driver.sigs.k8s.io/topics/best-practices
  title: Driver security and operational practices
---

# Secrets Store CSI Driver

Secrets Store CSI Driver mounts values from an external secret store into a Pod as files. A separate provider plugin understands the external store. Choose this pattern when an application can read files and you want to review the mount lifecycle separately from Kubernetes Secret synchronization.[^driver-concepts][^providers]

For a Linux Pod, the relevant volume fragment looks like this:

```yaml
volumeMounts:
  - name: credentials
    mountPath: /mnt/secrets
    readOnly: true
volumes:
  - name: credentials
    csi:
      driver: secrets-store.csi.k8s.io
      readOnly: true
      volumeAttributes:
        secretProviderClass: app-store
```

What it does: connects a container mount to an existing `app-store` SecretProviderClass in the Pod's namespace. These fields belong under the container and Pod spec respectively; this is a fragment, not a complete manifest. The node must have the driver and chosen provider, and the provider must be configured to expose the required files.[^driver-concepts]

## Components and request flow

A `SecretProviderClass` names a provider and contains its provider-specific object selection/configuration. When Kubernetes prepares the Pod's CSI volume, the node driver calls the plugin, which retrieves the allowed external objects and supplies mounted content. Provider identity and supported features depend on that adapter; installing the core driver alone does not configure AWS, Azure, GCP or Vault access.[^driver-concepts][^providers]

This is different from an application-data CSI driver such as a persistent block/filesystem driver. A secret delivery mount is not a database volume or backup mechanism. For workload authorization, start at the provider's instructions and the [EKS identity comparison](../../../cross-topic-guides/eks-workload-identity.md), rather than assuming an ESO controller identity also authorizes CSI requests.

## Optional Kubernetes Secret synchronization

A provider class can include a target mapping:

```yaml
secretObjects:
  - secretName: app-credentials
    type: Opaque
    data:
      - objectName: password
        key: password
```

What it does: maps a mounted object/file named `password` to a key in an optional Kubernetes Secret. This is a fragment of `SecretProviderClass.spec`; it requires the installation's sync permissions and a consuming Pod mount. If the provider uses an alias for the mounted file, match that alias.[^sync]

In the reviewed release, Secret synchronization starts when a Pod mounts the CSI volume. Applying the provider class alone is insufficient. When all consuming Pods are deleted, the synchronized Secret is deleted too. Review this before treating that Secret as an independently managed shared credential.[^sync]

If the application needs a Kubernetes Secret even without a CSI consumer, compare [ESO](external-secrets-operator.md) and its explicit target lifecycle. Enabling CSI sync also copies the value into the Kubernetes API store, changing the intended storage boundary.

## Rotation has two stages

The driver can update a mounted value; the application must then use it. A process holding an old file descriptor or caching the credential needs a reload design. An environment variable populated from a synchronized Secret needs a container restart to adopt the changed value.[^rotation]

For driver 1.6.2, the pinned runtime source documents `--enable-secret-rotation=false` by default and a `--rotation-poll-interval` default of two minutes. Its release documentation describes the corresponding Helm rotation settings. Verify the installed release's flags and feature state before relying on refresh; do not assume that mounting once enables rotation.[^rotation-flags][^rotation]

Use a normal volume mount when you expect file updates, and test the application's reopen/reload path. The [Secret consumption guide](secret-management.md#delivery-is-not-automatic-application-reload) explains the separate environment-variable and `subPath` limitations. The synthetic lab exercises ordinary Kubernetes Secret projection, not this CSI driver's rotation implementation.

## Diagnose mount state and application state separately

```bash
kubectl describe pod secret-reader -n demo
kubectl get secretproviderclass app-store -n demo
kubectl get secretproviderclasspodstatus -n demo
```

What it does: inspects Pod mount failures, the referenced provider class and driver-created mount status. Replace names with an authorized workload. Treat events, external identifiers and versions as sensitive metadata even when values are not printed.

`SecretProviderClassPodStatus` tracks the Pod/provider-class binding and loaded object versions. It helps establish what the driver mounted, not whether an application successfully authenticated with the new credential.[^rotation]

| Symptom | Review |
| --- | --- |
| New Pod cannot mount | Driver/provider on the scheduled node, class namespace, provider permissions, source object and connectivity. |
| Mount is present but stale | Rotation configuration, provider support and observed object versions. |
| File changes but application is stale | File descriptor/cache behavior, `subPath`, environment variables and reload implementation. |
| Synced Secret disappears | Consuming Pod lifecycle and optional sync ownership. |

A provider/node delivery problem can affect new Pod startup differently from an application already holding a value. Include node replacement and provider recovery in your own acceptance tests rather than inferring availability from a running Pod alone.

## Security, operations and cleanup

Review driver and provider privileges, node access, mounted-file permissions and exposure through optional synchronized copies. The upstream best-practice guidance also covers limiting installation features and avoiding unnecessary synchronization. A read-only container mount is useful, but it does not replace the identity and access review.[^best-practices]

Keep driver, provider plugin and external-store versions in the deployment inventory. Confirm supported node operating systems and features for that combination. Removing a lab Pod/provider class should not remove a shared driver installation used by other workloads.

## Evidence and limits

Official references reviewed on 2026-12-14. Rotation flags, defaults and sync lifecycle are grounded in the driver 1.6.2 tag; other architecture/provider pages describe their own current documentation. The versioned runtime source was checked alongside the release documentation rather than inferring behavior from a moving `latest` page.

No CSI driver/provider, external store, node mount or CSI rotation was executed in this batch. The [synthetic ESO lab](secret-delivery-lab.md) covers a different delivery path and is not CSI runtime evidence. Provider-backed mounting, rotation, last-consumer deletion and node replacement remain open. This page remains draft with no assigned human reviewer.

## Related links

- [Secret-management patterns](secret-management.md)
- [External Secrets Operator](external-secrets-operator.md)
- [Storage and snapshots](storage-and-snapshots.md)
- [Synthetic ESO delivery lab](secret-delivery-lab.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^driver-concepts]: [Driver architecture and SecretProviderClass](https://secrets-store-csi-driver.sigs.k8s.io/concepts.html).
[^rotation]: [CSI Driver 1.6.2 rotation documentation](https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/secret-auto-rotation.md).
[^rotation-flags]: [CSI Driver 1.6.2 runtime flags](https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/cmd/secrets-store-csi-driver/main.go).
[^sync]: [CSI Driver 1.6.2 optional Secret sync](https://github.com/kubernetes-sigs/secrets-store-csi-driver/blob/v1.6.2/docs/book/src/topics/sync-as-kubernetes-secret.md).
[^providers]: [Provider interface and supported features](https://secrets-store-csi-driver.sigs.k8s.io/providers).
[^best-practices]: [Driver security and operational practices](https://secrets-store-csi-driver.sigs.k8s.io/topics/best-practices).
