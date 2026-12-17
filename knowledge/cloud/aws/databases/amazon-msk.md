---
type: "Explanation"
title: "Amazon MSK"
description: "Use this page to understand when Amazon Managed Streaming for Apache Kafka is the right AWS home for Kafka workloads."
tags: [cloud, aws, databases]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: msk-bootstrap-cli
    title: AWS CLI get-bootstrap-brokers reference
    resource: https://docs.aws.amazon.com/cli/latest/reference/kafka/get-bootstrap-brokers.html
  - id: msk-connectivity
    title: Amazon MSK troubleshooting
    resource: https://docs.aws.amazon.com/msk/latest/developerguide/troubleshooting.html
  - id: msk-iam-client
    title: Amazon MSK client configuration for IAM access control
    resource: https://docs.aws.amazon.com/msk/latest/developerguide/configure-clients-for-iam-access-control.html
---

# Amazon MSK

## Purpose

Use this page to understand when Amazon Managed Streaming for Apache Kafka is the right AWS home for Kafka workloads.

## What MSK manages

Amazon MSK provides managed control-plane operations for Apache Kafka clusters while applications continue to use Kafka-compatible producers, consumers, topics, and APIs.

| Area | MSK helps with | You still design |
| --- | --- | --- |
| Cluster lifecycle | Create, update, and delete clusters. | Topic strategy, schemas, producers, and consumers. |
| Availability | Multi-AZ broker placement options. | Replication factor, client retry behavior, and failure handling. |
| Security | AWS networking and authentication integrations. | Least privilege, topic authorization, and secret handling. |
| Monitoring | CloudWatch and service metrics. | Alerts, dashboards, lag ownership, and runbooks. |

## EKS client considerations

- Put clients and brokers in reachable VPC networking paths.
- Treat bootstrap broker addresses, TLS, and authentication as environment-specific configuration.
- Monitor consumer lag per consumer group.
- Keep retry and dead-letter behavior explicit in application code.

## Diagnose bootstrap connection failures

Set `MSK_CLUSTER_ARN` to the cluster ARN and `AWS_REGION` to its Region.
Use the read-only AWS CLI command to list the bootstrap addresses
available for that cluster.[^msk-bootstrap-cli]

```bash
aws kafka get-bootstrap-brokers --cluster-arn "$MSK_CLUSTER_ARN" \
  --region "$AWS_REGION" --output json
```

For example, use `BootstrapBrokerStringSaslIam` for standard private IAM
connectivity when that field is present. For IAM access through MSK
multi-VPC private connectivity, use the corresponding
`BootstrapBrokerStringVpcConnectivitySaslIam` field.[^msk-bootstrap-cli]

Test DNS resolution and TCP reachability to the returned hosts and ports
from the application's network. If the socket cannot connect, inspect the
network path before changing Kafka client settings. If it connects, check
the TLS and SASL configuration and the credentials used by the client.
AWS documents `AWS_MSK_IAM` and `SASL_OAUTHBEARER` for Java IAM clients,
with language-specific configuration for other clients.[^msk-connectivity][^msk-iam-client]

## Related links

- [Kafka fundamentals](../../../databases/kafka/fundamentals.md)
- [Kafka operations](../../../databases/kafka/operations.md)
- [EKS to MSK applications](../../../cross-topic-guides/eks-to-msk-applications.md)
- [Amazon MSK documentation](https://docs.aws.amazon.com/msk/)
- [Back to AWS databases](index.md)
- [Back to AWS index](../index.md)
- [Back to root index](../../../../README.md)

[^msk-bootstrap-cli]: [AWS CLI get-bootstrap-brokers reference](https://docs.aws.amazon.com/cli/latest/reference/kafka/get-bootstrap-brokers.html)
[^msk-connectivity]: [Amazon MSK troubleshooting](https://docs.aws.amazon.com/msk/latest/developerguide/troubleshooting.html)
[^msk-iam-client]: [Amazon MSK client configuration for IAM access control](https://docs.aws.amazon.com/msk/latest/developerguide/configure-clients-for-iam-access-control.html)
