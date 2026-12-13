---
type: "Explanation"
title: "Flux"
description: "Use this page to understand Flux as a GitOps toolkit for Kubernetes."
tags: [kubernetes, applications-and-tools, flux]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: flux-components
    title: Flux GitOps Toolkit components
    resource: https://fluxcd.io/flux/components/
  - id: flux-git-repository
    title: Flux GitRepository status
    resource: https://fluxcd.io/flux/components/source/gitrepositories/
  - id: flux-kustomization
    title: Flux Kustomization status
    resource: https://fluxcd.io/flux/components/kustomize/kustomizations/
---

# Flux

## Purpose

Use this page to understand Flux as a GitOps toolkit for Kubernetes.

## Flux building blocks

Flux splits source retrieval and reconciliation across controllers.[^flux-components]

| Controller | Responsibility |
| --- | --- |
| source-controller | Fetches Git, Helm, bucket, or OCI sources and turns them into artifacts. |
| kustomize-controller | Applies Kustomize-based desired state. |
| helm-controller | Reconciles Helm releases. |
| notification-controller | Sends reconciliation events and receives webhooks. |
| image automation controllers | Detect and write image updates back to Git. |

## Check whether Flux fetched or applied a Git commit

For a Kustomization backed by a GitRepository, inspect the source and
apply status separately. Begin with the source named in the
Kustomization's `spec.sourceRef`.[^flux-git-repository][^flux-kustomization]

```bash
kubectl get kustomization apps -n flux-system -o yaml
kubectl get gitrepository platform -n flux-system -o yaml
```

What it does: reads the Kustomization and GitRepository. Replace both
resource names and namespaces with those in your cluster. The
GitRepository's `status.artifact.revision` identifies the fetched
revision. The Kustomization's `status.lastAppliedRevision` identifies
the revision it last applied successfully.[^flux-git-repository][^flux-kustomization]

If the expected commit is missing from the source artifact, check the
GitRepository's reference and conditions. If the artifact contains the
expected revision and the Kustomization still reports an older one,
check the Kustomization's conditions, including any dependency, build,
apply, or health-check failure it reports.[^flux-git-repository][^flux-kustomization]

## Repository design habits

- Separate infrastructure, platform, and application concerns.
- Keep environment overlays explicit.
- Use dependency ordering when one reconciled object depends on another.
- Protect Git write permissions for image automation.

## Related links

- [GitOps](gitops.md)
- [Flux reconciliation and Helm releases](flux-reconciliation-and-helm.md)
- [Argo CD vs. Flux](argo-cd-vs-flux.md)
- [Flux documentation](https://fluxcd.io/flux/)
- [Back to Kubernetes applications and tools](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^flux-components]: [Flux GitOps Toolkit components](https://fluxcd.io/flux/components/)
[^flux-git-repository]: [Flux GitRepository status](https://fluxcd.io/flux/components/source/gitrepositories/)
[^flux-kustomization]: [Flux Kustomization status](https://fluxcd.io/flux/components/kustomize/kustomizations/)
