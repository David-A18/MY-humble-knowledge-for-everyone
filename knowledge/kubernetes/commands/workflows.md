---
type: "How-to Guide"
title: "Kubernetes command workflows"
description: "Provide repeatable command sequences for common operational workflows: inspecting a workload, deploying safely, rolling back, debugging service reachability, and checking resource pressure."
tags: [kubernetes, workflows]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: preview
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/
    title: kubectl diff
  - id: status
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_status/
    title: kubectl rollout status
  - id: undo
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_undo/
    title: kubectl rollout undo
  - id: deployment
    resource: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
    title: Kubernetes Deployment controller
  - id: resource-metrics
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_top/
    title: kubectl top reference
---

# Kubernetes command workflows

## Purpose

Provide repeatable command sequences for common operational workflows: inspecting a workload, deploying safely, rolling back, debugging service reachability, and checking resource pressure.

## Inspect a workload

Use this when an application looks unhealthy or a deployment needs a quick status check.

```bash
kubectl get deploy,rs,pods -n app -l app.kubernetes.io/name=web
kubectl describe deployment/web -n app
kubectl get events -n app --sort-by=.lastTimestamp
kubectl logs deployment/web -n app --tail=100
```

What it does: checks the Deployment, related ReplicaSets and pods, reviews recent events, and reads recent logs.

Expected signals:

- Pods show `Running` or `Completed` when expected.
- Deployment conditions show progress and availability.
- Events do not show repeated image pull, scheduling, probe, or mount failures.

## Deploy safely

Use this for manifest-based changes when the repository or pipeline is the source of truth.

```bash
kubectl config current-context
kubectl diff -n app -f k8s/
```

Review the preview before applying. Exit code 0 means no differences, 1
means changes are present, and a higher code signals an error.[^preview]

```bash
kubectl apply -n app -f k8s/
kubectl rollout status deployment/web -n app --timeout=2m
kubectl get pods -n app -l app.kubernetes.io/name=web -o wide
```

The bounded wait reports rollout progress. If another rollout starts, the
default watch follows the latest revision. In a pipeline that knows which
revision it deployed, pass `--revision=N` with that number so a newer rollout
interrupts the watch.[^status]

> [!IMPORTANT]
> In EKS, also confirm the AWS identity behind your kubeconfig with `aws sts get-caller-identity` when access depends on assumed roles.

## Roll back a failed deployment

Inspect the failure and pick a known-good revision before changing the live
Deployment.[^deployment][^undo]

```bash
kubectl rollout status deployment/web -n app --timeout=2m
kubectl describe deployment/web -n app
kubectl rollout history deployment/web -n app
```

A client watch timeout means the wait ended. In the Deployment conditions,
`ProgressDeadlineExceeded` means the controller reported stalled progress.
Check events for the cause before deciding whether to roll back.[^status][^deployment]

> [!WARNING]
> Rollback changes the live Pod template. Confirm the target revision and
> reconcile any Git-managed desired state so it agrees with the recovery.
> Deployment rollback does not undo other objects or data changes.[^deployment][^undo]

If revision 3 is the known-good target, use the following commands. Replace
`3` with the revision verified in your cluster.[^undo]

```bash
kubectl rollout undo deployment/web -n app --to-revision=3
kubectl rollout status deployment/web -n app --timeout=2m
```

## Debug service reachability

Use this when pods are running but users or internal callers cannot reach the application.

```bash
kubectl get svc,endpoints,endpointslice -n app
kubectl describe svc web -n app
kubectl get pods -n app -l app.kubernetes.io/name=web -o wide
kubectl port-forward svc/web 8080:80 -n app
```

What it does: checks Service objects, endpoint population, selected pods, and local connectivity through a port-forward.

If endpoints are missing:

- Confirm the Service selector matches pod labels.
- Confirm pods are Ready.
- Review readiness probe failures in pod events.

## Check resource pressure

Use this when pods are Pending, evicted, throttled, or restarting under load.

```bash
kubectl top pods -n app
kubectl top nodes
kubectl describe pod <pod-name> -n app
kubectl describe node <node-name>
```

What it does: checks live CPU/memory metrics, pod scheduling details, and node pressure or capacity signals.

`kubectl top` needs the resource Metrics API, typically served by Metrics
Server. If the command reports that the API is unavailable, check the
cluster's metrics service before interpreting the absence of a reading.
When it succeeds, use the output as a recent CPU and memory sample. The
values are designed for autoscaling and can differ from operating-system
tools. To investigate an earlier restart or eviction, correlate the Pod
and node details with historical monitoring if available.[^resource-metrics]

## Official documentation

- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)
- [Debug pods](https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/)
- [Debug services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/)
- [Resource management for pods and containers](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)
- [Amazon EKS kubeconfig](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html)

## Related links

- [Back to Kubernetes commands](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^preview]: [kubectl diff](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/)
[^status]: [kubectl rollout status](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_status/)
[^undo]: [kubectl rollout undo](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_rollout/kubectl_rollout_undo/)
[^deployment]: [Kubernetes Deployment controller](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)

[^resource-metrics]: [kubectl top reference](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_top/)
