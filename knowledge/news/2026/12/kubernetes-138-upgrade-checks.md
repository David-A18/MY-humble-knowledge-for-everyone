---
type: News Brief
title: Kubernetes 1.38 changes kubectl and API compatibility
description: Check client scripts and API discovery consumers before adopting Kubernetes 1.38.
tags: [news, kubernetes, developer-tools]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-16
stale_after: 2027-03-16
sources:
  - id: kubernetes-138-announcement
    title: Kubernetes 1.38 release announcement
    resource: https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/
  - id: kubernetes-138-release
    title: Kubernetes 1.38 release series
    resource: https://kubernetes.io/releases/1.38/
---

# Kubernetes 1.38 changes kubectl and API compatibility

## What changed

The Kubernetes project released 1.38.0 on 16 December 2026. In this
release, kubectl uses OpenAPI v3 for commands such as `apply` and
`diff`, and `kubectl explain` drops its fallback to OpenAPI v2.
The release also removes the old WebSocket opt-out variables for remote
commands and port forwarding.[^kubernetes-138-release][^kubernetes-138-announcement]

## What to check

Review CI scripts for `KUBECTL_REMOTE_COMMAND_WEBSOCKETS` and
`KUBECTL_PORT_FORWARD_WEBSOCKETS`. If scripts depended on those switches,
test remote commands and port forwarding through the same network path
that CI uses. Check API consumers for `metrics.k8s.io/v1alpha1` and
`apidiscovery.k8s.io/v2beta1`. Kubernetes 1.38 removes those API versions
and the release notes identify their stable replacements.[^kubernetes-138-announcement]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Kubernetes](../../../kubernetes/index.md)
- [Knowledge home](../../../index.md)

[^kubernetes-138-announcement]: [Kubernetes 1.38 release announcement](https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/)
[^kubernetes-138-release]: [Kubernetes 1.38 release series](https://kubernetes.io/releases/1.38/)
