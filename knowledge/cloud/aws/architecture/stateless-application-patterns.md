---
type: "Explanation"
title: "Stateless application patterns on AWS"
description: "Use this guide to move application compute toward replaceable, horizontally scalable replicas while keeping required state in services designed to persist, replicate, secure, and recover it."
tags: [cloud, aws, architecture]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: aws-stateless
    title: AWS Well-Architected stateless systems guidance
    resource: https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/rel_mitigate_interaction_failure_stateless.html
  - id: aws-terminate-instance
    title: AWS CLI Auto Scaling instance termination
    resource: https://docs.aws.amazon.com/cli/latest/reference/autoscaling/terminate-instance-in-auto-scaling-group.html
  - id: kubectl-delete
    title: Kubernetes kubectl delete reference
    resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_delete/
---

# Stateless application patterns on AWS

## Purpose

Use this guide to move application compute toward replaceable, horizontally scalable replicas while keeping required state in services designed to persist, replicate, secure, and recover it.

## Core rule

```text
If a replica can be destroyed and recreated without losing required
information or continuity, it behaves as stateless compute.
```

Stateless does not mean the application has no data. It means the compute instance does not privately own required history.

## How it works

Stateless compute moves durable state out of the replica and into shared services.

```text
ALB
  -> app replica A
  -> app replica B
  -> app replica C
        |
        +-> DynamoDB, RDS, S3, ElastiCache, SQS, MSK, Step Functions
```

Any healthy replica can serve the next request because required state is retrieved from shared stores or included in the request.

## Components

| Component | Role |
| --- | --- |
| Load balancer | Routes requests only to healthy replicas. |
| Auto Scaling group, ECS service, or Kubernetes Deployment | Maintains replaceable compute capacity. |
| Shared data store | Holds authoritative state. |
| Configuration store | Provides reproducible runtime settings. |
| Secret store | Provides credentials without baking them into images. |
| Queue or workflow service | Holds work while workers remain replaceable. |
| Observability pipeline | Keeps logs and metrics after a replica is gone. |

## State inventory

| State type | Avoid storing only in | Prefer |
| --- | --- | --- |
| Login session | Instance RAM or container filesystem. | Shared session store or token model. |
| User uploads | Local disk or container layer. | S3 or EFS where POSIX access is required. |
| Job progress | Process memory. | DynamoDB, RDS, SQS, Step Functions, or Kafka offsets. |
| Configuration | Manual SSH changes. | Image, IaC, Parameter Store, Secrets Manager, or AppConfig. |
| Logs | Local filesystem only. | CloudWatch Logs or another centralized store. |
| Cache | Authoritative local cache. | ElastiCache, MemoryDB, or rebuildable local cache. |

## Conversion workflow

1. List every piece of state the process uses.
2. Mark each item as authoritative, derived, or disposable.
3. Move authoritative state to a managed or shared service.
4. Make configuration reproducible from code or approved runtime stores.
5. Send logs, metrics, and traces off the replica.
6. Add graceful shutdown so in-flight work drains or checkpoints.
7. Terminate a healthy replica in a controlled test.

### Prove replaceability

In a disposable environment, establish a session with a synthetic user
and record which replica serves it. Replace that replica, then repeat
the request with the same session and verify that a different replica
serves it with the expected state.[^aws-stateless]

> [!WARNING]
> The following commands remove a running replica. Confirm the account or
> cluster and select one interchangeable application replica in the test
> environment.

```bash
aws autoscaling terminate-instance-in-auto-scaling-group \
  --instance-id i-0123456789abcdef0 \
  --no-should-decrement-desired-capacity
```

The request terminates one Auto Scaling instance while preserving the
group's desired capacity so Auto Scaling can replace it.[^aws-terminate-instance]

### Kubernetes replacement example

```bash
kubectl delete pod -n payments "$TEST_POD"
```

Set `TEST_POD` to the name of the test replica that served the original
request. Confirm a different replica serves the follow-up request and
check that the Deployment returns to its expected ready replica count.[^kubectl-delete][^aws-stateless]

## AWS patterns

| Workload | Stateless pattern | Stateful dependency |
| --- | --- | --- |
| Web API on ECS or EKS | Multiple interchangeable tasks or Pods. | RDS, DynamoDB, ElastiCache, S3. |
| Background worker | Replaceable workers consuming from a queue. | SQS backlog, Kafka topic, Step Functions state. |
| Lambda function | Treat every invocation as independent. | External state in AWS services. |
| WebSocket service | Externalize connection registry and user state. | DynamoDB, API Gateway WebSocket connection IDs. |
| Batch job | Checkpoint progress externally. | S3, database, queue, or workflow engine. |

## Common traps

| Trap | Why it hurts |
| --- | --- |
| Sticky sessions as the only session strategy. | Target failure still loses local session state. |
| Writing uploads to container layers. | Data disappears when the container is replaced. |
| Treating Lambda `/tmp` as durable. | Execution environment reuse is not guaranteed. |
| Keeping logs only on instances. | Failed or replaced replicas remove diagnostic context. |
| Scaling down workers without draining. | In-flight jobs can be repeated or abandoned. |

## Validation checklist

- A new replica starts without manual SSH or console edits.
- Terminating a replica does not lose uploads, sessions, or job progress.
- Logs and metrics remain available after termination.
- Health checks remove bad replicas before users see errors.
- Graceful shutdown drains in-flight requests or checkpoints work.
- Backups protect state stores, not disposable compute nodes.

## Related links

- Official documentation: [AWS Well-Architected REL05-BP06: make systems stateless where possible (framework v13, 2025-02-25)](https://docs.aws.amazon.com/wellarchitected/2025-02-25/framework/rel_mitigate_interaction_failure_stateless.html)
- Official documentation: [AWS Lambda application design](https://docs.aws.amazon.com/lambda/latest/dg/concepts-application-design.html)
- [Stateful vs. stateless](stateful-vs-stateless.md)
- [Stateful networking](../networking/stateful-networking.md)
- [Back to AWS architecture](index.md)
- [Back to AWS index](../index.md)
- [Back to root index](../../../../README.md)

[^aws-stateless]: [AWS Well-Architected stateless systems guidance](https://docs.aws.amazon.com/wellarchitected/2024-06-27/framework/rel_mitigate_interaction_failure_stateless.html)
[^aws-terminate-instance]: [AWS CLI Auto Scaling instance termination](https://docs.aws.amazon.com/cli/latest/reference/autoscaling/terminate-instance-in-auto-scaling-group.html)
[^kubectl-delete]: [Kubernetes kubectl delete reference](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_delete/)
