---
type: "Explanation"
title: "CDN in front of EKS"
description: "Use this guide to place a CDN such as CloudFront or Akamai in front of workloads running on Amazon EKS."
tags: [cross-topic-guides, cdn-in-front-of-eks]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: cloudfront-origin-https
    title: AWS guidance for HTTPS to CloudFront custom origins
    resource: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-cloudfront-to-custom-origin.html
  - id: cloudfront-origin-502
    title: AWS CloudFront HTTP 502 troubleshooting
    resource: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/http-502-bad-gateway.html
---

# CDN in front of EKS

## Purpose

Use this guide to place a CDN such as CloudFront or Akamai in front of workloads running on Amazon EKS.

## Request path

1. User resolves the public hostname through DNS.
2. The CDN terminates TLS and evaluates cache, security, and routing rules.
3. Cacheable responses are served at the edge.
4. Dynamic requests go to the origin, often an AWS load balancer in front of Kubernetes ingress.
5. Kubernetes routes the request to the application Service and Pods.

## Design checklist

- Decide which paths are cacheable and which must always reach the origin.
- Keep origin access controlled so clients cannot bypass the CDN.
- Align CDN TLS names, ingress host rules, and application redirects.
- Monitor CDN errors, origin latency, ingress errors, and application errors together.
- Test rollback by lowering DNS TTLs and keeping the previous origin path available during migration.

## Diagnose HTTPS failures between CloudFront and the origin

For an EKS application behind an HTTPS load balancer, record the
CloudFront origin domain and whether the cache behavior forwards the
viewer `Host` header. Compare the applicable name with the certificate
served by the origin. A name mismatch can produce an HTTP 502 even
when the viewer-facing certificate is valid.[^cloudfront-origin-https][^cloudfront-origin-502]

For example, if the origin is `origin.example.com` and your behavior
forwards `Host: api.example.com`, check the origin certificate against
the forwarded name. Use an approved network path to inspect the origin
TLS handshake with that server name, then test the planned request
through CloudFront.[^cloudfront-origin-https][^cloudfront-origin-502]

## Navigation path

1. Start with [CDN and edge fundamentals](../cloud/edge/cdn-and-edge-fundamentals.md) if CDN terminology is new.
2. Use [Akamai vs. CloudFront](../cloud/edge/akamai-vs-cloudfront.md) to compare Akamai and AWS-native CloudFront. If you searched for "Acamai", the correct product name is Akamai.
3. Use [CDN caching and origin protection](../cloud/edge/cdn-caching-and-origin-protection.md) for cache keys, TTLs, purges, private origins, and bypass controls.
4. Use [Multi-CDN operations](../cloud/edge/multi-cdn-operations.md) when both Akamai and CloudFront, or another provider pair, are active.

## Related links

- [CDN and edge fundamentals](../cloud/edge/cdn-and-edge-fundamentals.md)
- [Akamai vs. CloudFront](../cloud/edge/akamai-vs-cloudfront.md)
- [CDN caching and origin protection](../cloud/edge/cdn-caching-and-origin-protection.md)
- [Multi-CDN operations](../cloud/edge/multi-cdn-operations.md)
- [CloudFront](../cloud/aws/networking/cloudfront.md)
- [Kubernetes on AWS](kubernetes-on-aws.md)
- [Deploying to EKS](deploying-to-eks.md)
- [Back to cross-topic guides](index.md)
- [Back to root index](../../README.md)

[^cloudfront-origin-https]: [AWS guidance for HTTPS to CloudFront custom origins](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/using-https-cloudfront-to-custom-origin.html)
[^cloudfront-origin-502]: [AWS CloudFront HTTP 502 troubleshooting](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/http-502-bad-gateway.html)
