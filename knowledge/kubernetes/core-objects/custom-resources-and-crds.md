---
type: "Explanation"
title: "Custom resources and CRDs"
description: "Use this page to understand Kubernetes custom resources, CustomResourceDefinitions, and operators."
tags: [kubernetes, core-objects, custom-resources-and-crds]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: custom
    title: Kubernetes custom resources
    resource: https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/
  - id: versions
    title: CRD versioning
    resource: https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/
  - id: finalizers
    title: Kubernetes finalizers
    resource: https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/
  - id: operator
    title: Kubernetes operator pattern
    resource: https://kubernetes.io/docs/concepts/extend-kubernetes/operator/
---

# Custom resources and CRDs

## Purpose

Use this page to understand Kubernetes custom resources, CustomResourceDefinitions, and operators.

## Concepts

| Concept | Meaning |
| --- | --- |
| Custom resource | Extension object stored through the Kubernetes API.[^custom] |
| CustomResourceDefinition | API object that defines a new custom resource type.[^custom] |
| Controller | Process that watches resources and reconciles desired state.[^operator] |
| Operator | Controller pattern that encodes operational knowledge for an application or platform.[^operator] |

## API and controller responsibilities

The CRD defines the API type and its validation schema. A controller
can watch objects of that type and act on their desired state. If
deletion stalls, check the object's finalizers and the controller
responsible for completing that cleanup.[^custom][^operator][^finalizers]

## Check a CRD before retiring an API version

A version with `served: true` is available to clients. The version
with `storage: true` is used for new writes. Changing the storage
version leaves existing objects in their previous encoding until
they are rewritten.[^versions]

```bash
kubectl get crd crontabs.example.com -o yaml
```

What it does: reads the CRD definition and its status. Replace
`crontabs.example.com` with the CRD name. Compare `spec.versions` with
`status.storedVersions`. If a version you plan to remove still appears
in `status.storedVersions`, complete the storage migration and verify
the status before removing the version from the CRD. Check separately
that clients have moved off the old API version.[^versions]

## Related links

- [Crossplane](../crossplane/index.md)
- [Kubernetes custom resources documentation](https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
- [CRD task documentation](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
- [Back to Kubernetes core objects](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^custom]: [Kubernetes custom resources](https://kubernetes.io/docs/concepts/extend-kubernetes/api-extension/custom-resources/)
[^versions]: [CRD versioning](https://kubernetes.io/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning/)
[^finalizers]: [Kubernetes finalizers](https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/)
[^operator]: [Kubernetes operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/)
