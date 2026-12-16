---
type: "Explanation"
title: "CDN and edge fundamentals"
description: "Use this page to understand the basic CDN and edge-computing vocabulary used by CloudFront, Akamai, and multi-CDN designs."
tags: [cloud, edge, cdn-and-edge-fundamentals]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: cloudfront-cache-policy-ttl
    title: CloudFront cache policy time-to-live settings
    resource: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cache-key-understand-cache-policy.html#cache-policy-ttl
---

# CDN and edge fundamentals

## Purpose

Use this page to understand the basic CDN and edge-computing vocabulary used by CloudFront, Akamai, and multi-CDN designs.

## Key concepts

| Concept | Meaning | Why it matters |
| --- | --- | --- |
| Edge location | Provider location close to users. | Reduces latency and absorbs traffic away from the origin. |
| Cache hit | Edge already has a valid response. | Improves performance and reduces origin load. |
| Cache miss | Edge must fetch from the origin. | Adds latency and origin cost. |
| Origin | Backend source such as S3, ALB, API, or custom server. | Must be protected from direct and excessive traffic. |
| Edge compute | Code that runs near the viewer or request path. | Useful for redirects, header changes, lightweight auth, or personalization. |

## Design checklist

- Identify which responses are cacheable and for how long.
- Keep cache keys deliberate; extra headers, cookies, or query strings reduce hit ratio.
- Protect origins with private access, allow lists, signed requests, or service-native controls.
- Monitor cache hit ratio, origin latency, errors, and edge security events.
- Plan DNS, TLS, and rollback before CDN migrations.

## Check the CDN policy alongside origin headers

CloudFront combines the cache policy's TTL settings with cache headers
from the origin. A positive minimum TTL can make a cacheable response
stay in the edge cache even when the origin sends
`Cache-Control: no-store`. Setting the minimum, default, and maximum
TTL to zero disables CloudFront caching for that policy.[^cloudfront-cache-policy-ttl]

For example, if a test API response with `Cache-Control: no-store`
appears to be reused, identify the cache behavior that matched the path
and check its minimum TTL. Use a disposable route that returns a
different marker on each origin request. Send repeated requests with
the same cache-key inputs and compare the markers with origin logs
before and after changing the policy.[^cloudfront-cache-policy-ttl]

## Related links

- [Akamai vs. CloudFront](akamai-vs-cloudfront.md)
- [CloudFront](../aws/networking/cloudfront.md)
- [Amazon CloudFront documentation](https://docs.aws.amazon.com/cloudfront/)
- [Back to edge and CDN index](index.md)
- [Back to cloud index](../index.md)
- [Back to root index](../../../README.md)

[^cloudfront-cache-policy-ttl]: [CloudFront cache policy time-to-live settings](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/cache-key-understand-cache-policy.html#cache-policy-ttl)
