---
type: "Explanation"
title: "EKS to MSK applications"
description: "Use this guide to connect Kubernetes applications on EKS to Amazon MSK."
tags: [cross-topic-guides, eks-to-msk-applications]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: msk-iam-consumer-actions
    title: AWS MSK client authorization use cases
    resource: https://docs.aws.amazon.com/msk/latest/developerguide/iam-access-control-use-cases.html
  - id: msk-iam-role-policy
    title: AWS MSK authorization policies for IAM roles
    resource: https://docs.aws.amazon.com/msk/latest/developerguide/create-iam-access-control-policies.html
---

# EKS to MSK applications

## Purpose

Use this guide to connect Kubernetes applications on EKS to Amazon MSK.

## Connection checklist

| Area | Check |
| --- | --- |
| Networking | EKS nodes or Pods can reach MSK broker endpoints through VPC routing and security groups. |
| Authentication | Client mechanism matches the MSK cluster configuration. |
| Configuration | Bootstrap brokers, TLS, credentials, and topic names are environment-specific. |
| Scaling | Consumer replicas do not exceed useful partition parallelism. |
| Operations | Consumer lag and application errors have clear owners. |

## Application design

- Keep producers idempotent where retries can duplicate writes.
- Commit consumer offsets after side effects are safe.
- Use dead-letter topics for events that cannot be processed.
- Avoid using Kafka as the only database for business state unless replay, retention, and recovery are designed.

## Verify IAM access for a consumer

When using MSK IAM access control, review the IAM policy for the
credentials the Kafka client actually uses. AWS lists the following
permissions for a consumer that joins a group.[^msk-iam-consumer-actions][^msk-iam-role-policy]

| Resource | Required actions |
| --- | --- |
| Cluster | `kafka-cluster:Connect` |
| Topic | `kafka-cluster:DescribeTopic`, `kafka-cluster:ReadData` |
| Consumer group | `kafka-cluster:DescribeGroup`, `kafka-cluster:AlterGroup` |

For example, if a client can authenticate but fails when joining
`orders-worker`, compare the group in its runtime configuration with
the group ARN allowed by the policy. Check topic and group grants
separately. Verify the policy in a test deployment using its own topic
and group, then check that an out-of-scope group fails authorization.[^msk-iam-consumer-actions][^msk-iam-role-policy]

## Related links

- [Amazon MSK](../cloud/aws/databases/amazon-msk.md)
- [Kafka fundamentals](../databases/kafka/fundamentals.md)
- [Kafka operations](../databases/kafka/operations.md)
- [Kubernetes on AWS](kubernetes-on-aws.md)
- [Back to cross-topic guides](index.md)
- [Back to root index](../../README.md)

[^msk-iam-consumer-actions]: [AWS MSK client authorization use cases](https://docs.aws.amazon.com/msk/latest/developerguide/iam-access-control-use-cases.html)
[^msk-iam-role-policy]: [AWS MSK authorization policies for IAM roles](https://docs.aws.amazon.com/msk/latest/developerguide/create-iam-access-control-policies.html)
