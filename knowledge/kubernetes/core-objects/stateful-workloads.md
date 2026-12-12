---
type: "Explanation"
title: "Stateful workloads"
description: "Use this page to understand Kubernetes objects and storage decisions for stateful workloads."
tags: [kubernetes, core-objects, stateful-workloads]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: statefulset
    title: StatefulSets
    resource: https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
  - id: pv
    title: Persistent volumes
    resource: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
  - id: sc
    title: Storage classes
    resource: https://kubernetes.io/docs/concepts/storage/storage-classes/
  - id: deployments
    title: Deployments
    resource: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
---

# Stateful workloads

## Purpose

Use this page to understand Kubernetes objects and storage decisions for stateful workloads.

## Workload choices

| Object | Use it for | Watch for |
| --- | --- | --- |
| Deployment | Stateless replicas. | Replicas are designed to be interchangeable.[^deployments] |
| StatefulSet | Pods needing stable identity or ordered rollout. | Configure an application's replication separately.[^statefulset] |
| PersistentVolumeClaim | Request storage for a Pod. | Storage can outlive a Pod.[^pv] |
| StorageClass | Defines dynamic provisioning behavior. | Binding mode affects scheduling and zone placement.[^sc] |

## Design reminders

- A StatefulSet gives Pods stable names and identities.[^statefulset]
- Persistent storage does not automatically provide backup, replication, or application-level high availability.
- Use `WaitForFirstConsumer` with a supported driver when storage placement should align with Pod scheduling.[^sc]
- Test restore and scale-down behavior before running stateful systems in production.
- Use tools such as Velero for Kubernetes resource and volume recovery, but keep database-native backups for strict consistency and point-in-time recovery.

## Check what happens to storage on scale-down

A StatefulSet's `persistentVolumeClaimRetentionPolicy` controls claims
created from its `volumeClaimTemplates`. The `whenScaled` field applies
when replicas are removed during scale-down, and `whenDeleted` applies
when the StatefulSet is deleted. Both default to `Retain`. When a Pod
fails and is replaced, the StatefulSet keeps its existing claim.
[^statefulset]

The bound PersistentVolume's reclaim policy takes effect once the claim
is deleted. With `Retain`, an administrator can recover the backing
storage manually. With `Delete`, supported volume plugins remove the
PersistentVolume and its backing storage.[^pv]

> [!WARNING]
> Before scaling down, check both policies. A StatefulSet with
> `whenScaled: Delete` can delete claims for removed replicas. If their
> volumes also use `Delete`, the backing storage can be lost.
> [^statefulset][^pv]

For example, inspect the StatefulSet and then look up the PersistentVolume
bound to each affected claim. Replace the example names with those from
your cluster.[^statefulset][^pv]

```bash
kubectl get statefulset example-db -n app -o yaml
kubectl get pvc data-example-db-2 -n app
kubectl get pv example-volume -o yaml
```

What it does: displays the workload's claim-retention settings, the
claim's bound volume name, and the volume's
`spec.persistentVolumeReclaimPolicy`. These checks are read-only.
[^statefulset][^pv]

## Related links

- [Stateful vs. stateless on AWS](../../cloud/aws/architecture/stateful-vs-stateless.md)
- [Velero storage and volume backups](../../migrations/velero/storage-and-volume-backups.md)
- [Kubernetes StatefulSet documentation](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)
- [Back to Kubernetes core objects](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^statefulset]: [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)
[^pv]: [Persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)
[^sc]: [Storage classes](https://kubernetes.io/docs/concepts/storage/storage-classes/)
[^deployments]: [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
