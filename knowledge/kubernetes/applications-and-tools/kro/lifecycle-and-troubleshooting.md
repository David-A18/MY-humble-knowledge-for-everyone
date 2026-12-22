---
type: Troubleshooting Guide
title: kro lifecycle and troubleshooting
description: Separate definition validation, instance reconciliation, and child-resource
  health.
tags:
- kubernetes
- kro
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: kro-access-control
  resource: https://kro.run/docs/advanced/access-control/
  title: kro access control
- id: kro-rgd-status
  resource: https://kro.run/0.9.4/docs/concepts/rgd/overview/#rgd-status-conditions
  title: kro 0.9.4 RGD status conditions
- id: kro-v0-9-4-implementation
  resource: https://github.com/kro-run/kro/tree/v0.9.4
  title: kro v0.9.4 implementation
---

# kro lifecycle and troubleshooting

## Purpose

Separate definition validation, instance reconciliation, and child-resource health.

Sources reviewed: 2026-10-29. See the [validation record](../../../../governance/archive/knowledge-base-audit.md) for executed checks and unexecuted runtime labs.

## Inspect in dependency order

```bash
kubectl get resourcegraphdefinition webapp -o yaml
kubectl get webapp demo -n kro-lab -o yaml
kubectl get deploy,replicaset,pod,service -n kro-lab
kubectl get events -n kro-lab --sort-by=.lastTimestamp
kubectl logs -n kro-system deployment/kro
```

What it does: follows definition -> instance -> children -> events -> controller. Deployment naming may differ if chart release values override it; discover it with `kubectl get deployments -n kro-system`.

| Failure | Evidence | Action |
| --- | --- | --- |
| Generated kind missing | RGD conditions and controller logs | Fix schema/expression or missing dependency. |
| Instance does not progress | Referenced outputs and child conditions | Find the earliest blocked resource. |
| Image never becomes ready | Pod events and image reference | Restore an available image. |
| API update rejected | CRD schema and existing instances | Design a compatible change or migration. |
| Deletion stalls | Finalizers, children, controller health | Restore reconciliation before manual removal. |

## Diagnose definition status in kro 0.9.4

Read `status.conditions` from the first command above. If `Ready` is `False` or `Unknown`, inspect the
`reason` and `message` on the conditions that have yet to reach `True`.[^kro-rgd-status]

| Condition | Where to investigate |
| --- | --- |
| `GraphAccepted` | Read the rejection message and check the definition schema and CEL expressions. |
| `GraphRevisionsResolved` | Check whether the newest graph revision has compiled and become active. |
| `KindReady` | Check whether the API server accepted the generated CRD. |
| `ControllerReady` | Check whether kro registered the controller for the generated kind. |

A failed latest revision can stall instances even when older revisions compiled successfully. Check the
revision list with `kubectl get gr` and submit a valid definition to restore progress. Once the RGD reports
`Ready=True`, move on to the instance and its children to diagnose workload health.[^kro-rgd-status]

## Production boundaries

RGD authors can influence resources created by a controller with its configured privileges. Restrict definition authoring and controller RBAC, especially across namespaces or cloud-provider CRDs. Tenant instance permissions alone do not fully constrain a privileged platform definition.

Track RGD revisions, controller version, errors, reconciliation latency, and instance conditions. Test definition updates against representative existing objects. Treat controller upgrades, CRD changes, and dependent-provider upgrades as separate compatibility changes.

> [!WARNING]
> Removing finalizers can orphan resources or bypass cleanup. First understand ownership, external resources, and retention requirements. Never uninstall shared generated APIs as a troubleshooting shortcut.

Source references: [^kro-access-control][^kro-v0-9-4-implementation]

## Related links

- [kro 0.9.4 RGD status conditions](https://kro.run/0.9.4/docs/concepts/rgd/overview/#rgd-status-conditions)

- [kro access control](https://kro.run/docs/advanced/access-control/)
- [kro v0.9.4 implementation](https://github.com/kro-run/kro/tree/v0.9.4)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^kro-access-control]: [kro access control](https://kro.run/docs/advanced/access-control/).
[^kro-v0-9-4-implementation]: [kro v0.9.4 implementation](https://github.com/kro-run/kro/tree/v0.9.4).
[^kro-rgd-status]: [kro 0.9.4 RGD status conditions](https://kro.run/0.9.4/docs/concepts/rgd/overview/#rgd-status-conditions).
