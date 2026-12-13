---
type: "Explanation"
title: "Argo CD vs. Flux"
description: "Use this page to compare Argo CD and Flux for Kubernetes GitOps delivery."
tags: [kubernetes, applications-and-tools, argo-cd-vs-flux]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: argo-overview
    title: Argo CD overview
    resource: https://argo-cd.readthedocs.io/en/stable/
  - id: argo-sync-options
    title: Argo CD sync options
    resource: https://argo-cd.readthedocs.io/en/stable/user-guide/sync-options/#fail-the-sync-if-a-shared-resource-is-found
  - id: flux-components
    title: Flux GitOps Toolkit components
    resource: https://fluxcd.io/flux/components/
  - id: flux-inventory
    title: Flux Kustomization inventory
    resource: https://fluxcd.io/flux/components/kustomize/kustomizations/#inventory
---

# Argo CD vs. Flux

## Purpose

Use this page to compare Argo CD and Flux for Kubernetes GitOps delivery.

## Comparison

| Area | Argo CD | Flux |
| --- | --- | --- |
| Operating model | Uses Applications as the unit of deployment.[^argo-overview] | Composes source, Kustomize, Helm, notification, and image automation controllers.[^flux-components] |
| What to evaluate | Check the Web UI, application health, and manual or automated sync workflows.[^argo-overview] | Check how teams will define sources, reconciliation, and image updates with the controllers they need.[^flux-components] |

## Keep resource ownership clear

When both tools operate in a cluster, assign each managed object to one
delivery owner. Review the rendered resources from both sources by API
group, kind, namespace, and name. Include cluster-scoped resources in
the review because namespace boundaries do not separate those objects.
Flux also records successfully applied objects in the Kustomization's
`status.inventory`, which you can compare with the current plan.[^flux-inventory]

For example, if both sources render the same certificate controller
Deployment, pick which controller manages it and review pruning
behavior before removing it from either source. Argo CD's
`FailOnSharedResource=true` detects resources already applied by another
Argo CD Application. Check overlaps with Flux separately.
[^argo-sync-options][^flux-inventory]

## Related links

- [GitOps](gitops.md)
- [Flux](flux.md)
- [Argo CD documentation](https://argo-cd.readthedocs.io/)
- [Flux documentation](https://fluxcd.io/flux/)
- [Back to Kubernetes applications and tools](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^argo-overview]: [Argo CD overview](https://argo-cd.readthedocs.io/en/stable/)
[^argo-sync-options]: [Argo CD sync options](https://argo-cd.readthedocs.io/en/stable/user-guide/sync-options/#fail-the-sync-if-a-shared-resource-is-found)
[^flux-components]: [Flux GitOps Toolkit components](https://fluxcd.io/flux/components/)
[^flux-inventory]: [Flux Kustomization inventory](https://fluxcd.io/flux/components/kustomize/kustomizations/#inventory)
