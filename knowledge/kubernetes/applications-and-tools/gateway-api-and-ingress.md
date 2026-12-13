---
type: "Explanation"
title: "Gateway API and Ingress"
description: "Use this page to choose between Kubernetes Ingress, Gateway API, and gateway-specific custom resources."
tags: [kubernetes, applications-and-tools, gateway-api-and-ingress]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: ingress
    title: Kubernetes Ingress
    resource: https://kubernetes.io/docs/concepts/services-networking/ingress/
  - id: gateway
    title: Kubernetes Gateway API
    resource: https://kubernetes.io/docs/concepts/services-networking/gateway/
  - id: conformance
    title: Gateway API conformance levels
    resource: https://gateway-api.sigs.k8s.io/docs/conformance/levels/
  - id: features
    title: Gateway API v1.7 implementation reports
    resource: https://gateway-api.sigs.k8s.io/docs/implementations/versions/v1.7/
---

# Gateway API and Ingress

## Purpose

Use this page to choose between Kubernetes Ingress, Gateway API, and gateway-specific custom resources.

## Comparison

| Option | Use it when | Watch for |
| --- | --- | --- |
| Ingress | You need simple HTTP routing. | Check controller-specific annotations before switching controllers.[^ingress] |
| Gateway API | You need role-oriented, extensible L4/L7 routing. | Check the controller's supported routes and features.[^gateway][^conformance] |
| Gateway-specific CRDs | You need vendor features beyond standard APIs. | Check which features that controller implements through extensions.[^gateway] |

## Gateway API roles

- Platform teams usually own `GatewayClass` and shared `Gateway` infrastructure.[^gateway]
- Application teams usually own `HTTPRoute` or other route resources.[^gateway]
- Security teams may own policy attachment, TLS, and allowed route boundaries.[^gateway]

## Check controller support before migrating

The Kubernetes project recommends Gateway API for new routing work.
Ingress remains a generally available API and is frozen, so Kubernetes
continues to support existing Ingress resources while new routing
features are developed in Gateway API.[^ingress]

Start by listing the behaviors your existing Ingress needs, including
annotations and any controller-specific path matching. Compare the
target controller's conformance report with the Gateway API bundle
version, controller version and mode, and Route type you plan to use.
A report covers the profiles and route types it lists. Extended features
need a separate check in that report.[^ingress][^conformance][^features]

For example, if an Ingress annotation rewrites URL paths, check the
`HTTPRoute Path Rewrite` column for the intended version and mode of your
controller. Then test a request through a staging Gateway and confirm the
upstream application receives the expected path before switching
traffic.[^features]

## Related links

- [Troubleshoot Gateway routing and TLS](../troubleshooting/gateway-route-and-tls.md)

- [Apache APISIX](apache-apisix.md)
- [Kubernetes Gateway API documentation](https://kubernetes.io/docs/concepts/services-networking/gateway/)
- [Gateway API project documentation](https://gateway-api.sigs.k8s.io/)
- [Back to Kubernetes applications and tools](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^ingress]: [Kubernetes Ingress](https://kubernetes.io/docs/concepts/services-networking/ingress/)
[^gateway]: [Kubernetes Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/)
[^conformance]: [Gateway API conformance levels](https://gateway-api.sigs.k8s.io/docs/conformance/levels/)
[^features]: [Gateway API v1.7 implementation reports](https://gateway-api.sigs.k8s.io/docs/implementations/versions/v1.7/)
