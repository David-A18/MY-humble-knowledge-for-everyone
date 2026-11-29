---
type: News Brief
title: Amazon API Gateway REST APIs add JWT authorizers
description: AWS adds built-in JSON Web Token validation for API Gateway REST APIs.
tags: [news, aws, api-gateway, authentication]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-11-29
stale_after: 2027-02-28
sources:
  - id: aws-announcement
    resource: https://aws.amazon.com/blogs/compute/securing-rest-apis-with-jwt-authorizers-in-amazon-api-gateway/
    title: AWS announcement and REST API JWT authorizer walkthrough
---

# Amazon API Gateway REST APIs add JWT authorizers

## What happened

On 17 November 2026, AWS announced JSON Web Token (JWT) authorizers for
API Gateway REST APIs. API Gateway can validate tokens from configured
issuers and audiences and check scopes on individual methods.[^aws-announcement]

## Why it matters

Teams that use a Lambda authorizer only to validate JWTs can evaluate the
built-in option. Keep a Lambda authorizer where the application needs
custom authorization logic or token introspection.[^aws-announcement]

## What to do

Compare your existing authorization rules with the supported issuer,
audience, and scope checks. In a test stage, call an actual deployed method
with a token that has the required scope and another that lacks it. The
authorizer test action skips method scope checks.[^aws-announcement]

## Related links

- [November 2026](index.md)
- [News](../../index.md)
- [AWS](../../../cloud/aws/index.md)
- [Knowledge home](../../../index.md)

[^aws-announcement]: [AWS announcement and REST API JWT authorizer walkthrough](https://aws.amazon.com/blogs/compute/securing-rest-apis-with-jwt-authorizers-in-amazon-api-gateway/)
