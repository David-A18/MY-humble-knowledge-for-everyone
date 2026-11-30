---
type: "How-to Guide"
title: "Kubernetes common commands"
description: "Collect common kubectl commands for applying manifests, comparing changes, managing rollouts, scaling workloads, deleting resources, filtering output, and exporting useful views."
tags: [kubernetes, common-commands]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: apply
    title: kubectl apply
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/
  - id: diff
    title: kubectl diff
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/
---

# Kubernetes common commands

## Purpose

Collect common `kubectl` commands for applying manifests, comparing changes, managing rollouts, scaling workloads, deleting resources, filtering output, and exporting useful views.

## Apply and compare changes

| Task | Command | When to use it |
| --- | --- | --- |
| Preview manifest changes | `kubectl diff -f <file-or-dir>` | Before applying declarative configuration.[^diff] |
| Apply manifests | `kubectl apply -f <file-or-dir>` | Create or update resources from YAML.[^apply] |
| Apply only matching manifests | `kubectl apply -f <dir> -l <selector>` | Limit apply to manifests whose labels match the selector.[^apply] |
| View live YAML | `kubectl get <type>/<name> -n <namespace> -o yaml` | Inspect the server-side object. |

### Preview and apply a manifest directory

Run the preview first.

```bash
kubectl diff -f k8s/
```

What it does: compares live objects with the configuration as it would be
applied. Exit code `0` means no differences, `1` means changes were found,
and a value above `1` means the preview failed. In CI, handle these outcomes
explicitly so a change does not look like a failed preview.[^diff]

> [!IMPORTANT]
> `kubectl apply` changes live cluster resources. Review the target context,
> namespace, and diff before applying the same files.[^apply]

```bash
kubectl apply -f k8s/
```

What it does: applies the reviewed manifest directory. A label filter
(`-l`) limits the selected objects. Pruning is a separate alpha option
(`--prune`) that can delete matching resources missing from the input.
For workflows already using pruning, include the same pruning scope in
the preview so it shows the proposed deletions.[^apply][^diff]


## Rollouts

| Task | Command | When to use it |
| --- | --- | --- |
| Check rollout status | `kubectl rollout status deployment/<name> -n <namespace>` | Wait for a Deployment to finish updating. |
| View rollout history | `kubectl rollout history deployment/<name> -n <namespace>` | See previous revisions. |
| Undo last rollout | `kubectl rollout undo deployment/<name> -n <namespace>` | Revert the latest Deployment revision. |
| Restart pods safely | `kubectl rollout restart deployment/<name> -n <namespace>` | Trigger new pods without changing the image or manifest. |

### Watch deployment rollout

```bash
kubectl rollout status deployment/web -n app
```

What it does: waits until the `web` Deployment completes or reports a rollout failure.

### Roll back a deployment

```bash
kubectl rollout history deployment/web -n app
kubectl rollout undo deployment/web -n app
kubectl rollout status deployment/web -n app
```

What it does: reviews revisions, reverts to the previous revision, and watches the rollback complete.

> [!WARNING]
> A rollback changes production behavior immediately. Confirm the image, configuration, and incident context before running it.

## Scale and delete

| Task | Command | When to use it |
| --- | --- | --- |
| Scale a deployment | `kubectl scale deployment/<name> --replicas=<count> -n <namespace>` | Temporarily change capacity. |
| Delete one resource | `kubectl delete <type>/<name> -n <namespace>` | Remove a known object. |
| Delete resources from files | `kubectl delete -f <file-or-dir>` | Tear down a manifest-managed resource set. |
| Delete completed jobs | `kubectl delete job <name> -n <namespace>` | Clean up old one-off work. |

### Temporarily scale a deployment

```bash
kubectl scale deployment/web --replicas=4 -n app
kubectl rollout status deployment/web -n app
```

What it does: changes desired replicas for the Deployment and waits for the new pods to become available.

> [!TIP]
> If GitOps or another controller owns the workload, make the replica change in the source of truth or expect the controller to revert it.

### Delete a resource

```bash
kubectl delete job/db-migration-20260712 -n app
```

What it does: deletes the named Job and the pods owned by that Job.

> [!WARNING]
> `kubectl delete` removes live resources. Check owner references and persistent storage behavior before deleting workloads or PVCs.

## Select and format output

| Task | Command | When to use it |
| --- | --- | --- |
| Filter by label | `kubectl get pods -l app=<name> -n <namespace>` | Find resources that belong to one app. |
| Filter by field | `kubectl get pods --field-selector=status.phase=Running -n <namespace>` | Find resources by supported object fields. |
| Print names only | `kubectl get pods -n <namespace> -o name` | Feed resources into scripts or review concise output. |
| Print JSON | `kubectl get deployment/<name> -n <namespace> -o json` | Inspect structured data with tools. |
| Print custom columns | `kubectl get pods -n <namespace> -o custom-columns=NAME:.metadata.name,NODE:.spec.nodeName` | Build readable operational views. |

### Find pods for one application

```bash
kubectl get pods -n app -l app.kubernetes.io/name=web
```

What it does: lists only pods that match the recommended application label.

### Show pod placement

```bash
kubectl get pods -n app -o custom-columns=NAME:.metadata.name,NODE:.spec.nodeName,PHASE:.status.phase
```

What it does: prints pod name, node, and phase in a compact table.

## Official documentation

- [kubectl reference](https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands)
- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Recommended labels](https://kubernetes.io/docs/concepts/overview/working-with-objects/common-labels/)

## Related links

- [Back to Kubernetes commands](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^apply]: [kubectl apply](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_apply/)
[^diff]: [kubectl diff](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/)
