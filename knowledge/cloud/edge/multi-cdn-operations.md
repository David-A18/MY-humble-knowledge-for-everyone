---
type: "Explanation"
title: "Multi-CDN operations"
description: "Use this guide to operate more than one CDN provider without creating inconsistent cache, security, DNS, logging, or rollback behavior."
tags: [cloud, edge, multi-cdn-operations]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: route53-weighted-records
    title: AWS Route 53 weighted record settings
    resource: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-weighted.html
  - id: route53-health-routing
    title: AWS Route 53 health-based record selection
    resource: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-how-route-53-chooses-records.html
---

# Multi-CDN operations

## Purpose

Use this guide to operate more than one CDN provider without creating inconsistent cache, security, DNS, logging, or rollback behavior.

## When to use it

Use a multi-CDN design when provider resilience, regional performance, contract requirements, or migration risk justify the extra operational burden.

## Design model

```text
Users
  -> DNS or traffic steering
  -> CDN provider A or CDN provider B
  -> protected origin layer
  -> application
```

The CDNs should usually run in parallel, not in an accidental chain.

> [!WARNING]
> Avoid `User -> CDN A -> CDN B -> origin` unless there is a deliberate and tested reason. Chaining can duplicate caches, confuse client IP handling, add latency, and make purge behavior ambiguous.

## Components

| Component | Responsibility |
| --- | --- |
| Traffic steering | Chooses which CDN receives a request. |
| Provider configuration | Implements cache, TLS, security, and origin behavior in each CDN. |
| Origin layer | Serves the authoritative content or application response. |
| Behavior contract | Describes expected behavior in provider-neutral terms. |
| Observability pipeline | Normalizes logs, metrics, request IDs, and security events. |
| Purge automation | Removes or invalidates content across every active provider. |
| Rollback plan | Restores a known-good DNS and CDN configuration. |

## How request handling differs

Each CDN may name concepts differently. The architecture should still produce the same visible behavior.

```text
Provider A rule tree      Provider B cache behavior
        |                         |
        v                         v
same intended cache key, TTL, security policy, headers, and origin
```

What it does: gives engineers a way to compare outcomes instead of arguing over product-specific vocabulary.

## Shared behavior contract

Create a provider-neutral behavior contract before configuring either CDN.

| Area | Contract question |
| --- | --- |
| Hostnames | Which public names route to each CDN? |
| TLS | Where are certificates issued, stored, renewed, and tested? |
| Origins | Which origin hostnames are allowed, and how is direct access blocked? |
| Cache keys | Which headers, cookies, and query parameters affect the response? |
| TTLs | Which paths are long-cache, short-cache, or no-cache? |
| Security | Which WAF, bot, rate, and geoblocking rules must match? |
| Logs | Which fields are required for incident response and analytics? |
| Purge | How is one asset removed across every provider? |
| Rollback | How do DNS, CDN config, and origin changes roll back independently? |

### Example behavior contract

```yaml
path: /assets/*
cache:
  ttl_seconds: 86400
  query_parameters: ignore
security:
  waf_policy: baseline
headers:
  add:
    X-Content-Type-Options: nosniff
origin:
  name: origin-shop.example.com
  timeout_seconds: 10
```

What it does: describes the intended behavior once, then each CDN implementation maps it to that provider's controls.

## DNS and traffic steering

| Pattern | Use when | Watch for |
| --- | --- | --- |
| Weighted DNS | You need simple traffic split or migration. | DNS caching slows exact cutovers. |
| Latency routing | User geography and network path matter. | Validate with real-user monitoring. |
| Health-check failover | A provider or origin path can fail. | Health checks must test useful application behavior. |
| Manual CNAME switch | You need a controlled migration step. | Prepare rollback before lowering confidence. |

### Weighted migration example

```text
0% provider B
  -> validate config with test hostname
5% provider B
  -> watch errors, cache hit ratio, WAF actions, origin traffic
25% provider B
  -> compare user latency and support tickets
50% provider B
  -> confirm purge and rollback operations
100% provider B
  -> keep provider A ready until rollback window closes
```

The percentages are intended DNS weights. Route 53 applies weights when
choosing a DNS answer. Recursive resolvers can reuse that answer for its
TTL, so use CDN request metrics to measure the actual traffic split.[^route53-weighted-records]

### Test a shared-origin failure

For example, consider two Route 53 weighted records with health checks,
each pointing to a CDN that uses the same origin. If both checks fail,
Route 53 treats the records as healthy for DNS selection and can return
either endpoint. A DNS response therefore cannot confirm that either
CDN can serve the application.[^route53-health-routing]

In a test environment, probe each CDN through its own hostname and
compare application responses with the steering record's DNS answers.
Exercise both a one-provider failure and a shared-origin failure. Record
the DNS TTL and compare fresh lookups with an existing resolver's cached
answer before evaluating the rollback timing.[^route53-weighted-records][^route53-health-routing]

## Operational checklist

- Keep a single owner for cache-key policy.
- Test every high-risk path on every provider before production traffic.
- Use versioned asset filenames where possible.
- Keep purge tooling provider-aware and auditable.
- Normalize request IDs, client IP headers, and trace headers.
- Send CDN logs to a common analysis location.
- Document provider-specific limits and activation delays.
- Test origin failover, CDN failover, and DNS rollback separately.

## Common mistakes

| Mistake | Result | Safer approach |
| --- | --- | --- |
| Comparing only point-of-presence counts. | Misleading performance decision. | Test with target users and real workload paths. |
| Using different cache keys per provider. | Different users see different behavior. | Maintain a shared behavior contract. |
| Purging one CDN only. | Stale content persists in the other path. | Use a multi-provider purge runbook. |
| Logging different fields. | Incidents cannot be correlated. | Define required log fields before go-live. |
| Letting origins remain public. | CDN controls are bypassable. | Restrict origins and monitor direct access. |

## Incident checks

When behavior differs between providers, compare:

1. DNS answer and selected CDN.
2. TLS certificate and SNI.
3. Matched rule, behavior, or property.
4. Cache key inputs.
5. Forwarded headers, cookies, and query parameters.
6. Origin hostname and Host header.
7. WAF, bot, or rate-limit action.
8. Response headers and cache-control values.
9. Log fields and request IDs.

## Related links

- Official documentation: [Akamai Fast Purge](https://techdocs.akamai.com/purge-cache/reference/api)
- Official documentation: [CloudFront invalidations](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Invalidation.html)
- [CDN caching and origin protection](cdn-caching-and-origin-protection.md)
- [Akamai vs. CloudFront](akamai-vs-cloudfront.md)
- [CDN in front of EKS](../../cross-topic-guides/cdn-in-front-of-eks.md)
- [Back to edge and CDN](index.md)
- [Back to cloud index](../index.md)
- [Back to root index](../../../README.md)

[^route53-weighted-records]: [AWS Route 53 weighted record settings](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-values-weighted.html)
[^route53-health-routing]: [AWS Route 53 health-based record selection](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-how-route-53-chooses-records.html)
