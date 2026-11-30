---
type: "Explanation"
title: "Kafka consumer groups, lag, and replay"
description: "Use this guide to reason about Kafka consumer progress, scaling, lag, and safe replay."
tags: [databases, kafka, consumer-groups-lag-and-replay]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: consumer-api
    resource: https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html
    title: Apache Kafka 4.4 consumer API
  - id: group-operations
    resource: https://kafka.apache.org/44/operations/basic-kafka-operations/
    title: Apache Kafka 4.4 consumer group operations
---

# Kafka consumer groups, lag, and replay

## Purpose

Use this guide to reason about Kafka consumer progress, scaling, lag, and safe replay.

## Components

| Component | What it does |
| --- | --- |
| Topic | Named event log that stores records. |
| Partition | Ordered slice of a topic and the unit of consumer parallelism. |
| Offset | Position of a record inside one partition. |
| Consumer | Process that reads records from assigned partitions. |
| Consumer group | Logical application that shares partition assignments across consumers. |
| Group coordinator | Broker-side coordinator for membership, assignments, and committed offsets. |
| Lag | Distance between the latest available offset and the group's committed offset. |

## Consumer group model

A consumer group is one logical application made of one or more consumer instances.

```text
Topic: orders.v1 with 6 partitions

consumer group: payment-service
  pod-a -> partitions 0, 3
  pod-b -> partitions 1, 4
  pod-c -> partitions 2, 5
```

Within one group, a partition is assigned to one active consumer at a time. Different groups read the same topic independently.

## How it works

1. A consumer subscribes to one or more topics with a `group.id`.
2. The group protocol coordinates partition assignments among active members.[^consumer-api]
3. Consumers poll records from their assigned partitions.
4. The application processes the records.
5. The group commits offsets after the chosen safety point.
6. If a consumer joins, leaves, crashes, or stalls, the group rebalances.

Rebalancing is normal, but repeated rebalancing reduces useful processing time and often appears as rising lag.

## Scaling rule

| Situation | Result |
| --- | --- |
| Consumers fewer than partitions | Some consumers process multiple partitions. |
| Consumers equal partitions | Each consumer may process one partition. |
| Consumers more than partitions | Extra consumers are idle for that topic. |
| Hot partition exists | Adding consumers may not reduce lag enough. |

> [!IMPORTANT]
> For a single topic in one consumer group, useful parallelism is bounded by partition count. Scaling a Kubernetes Deployment past that count does not create more partition workers.

## Offset commits

Kafka tracks the consumer's current position separately from the group's
committed position. Polling can advance the current position before
processing finishes. Commit the position where processing should resume
after a restart. With asynchronous processing, a later record can finish
before an earlier one on the same partition. Wait until the earlier work
finishes before committing past it.[^consumer-api]

| Commit style | Use when | Risk |
| --- | --- | --- |
| Auto commit | Low-risk learning or simple consumers. | Can commit before processing is durable. |
| Manual commit after processing | Side effects must finish first. | A crash after side effect but before commit can duplicate work. |
| Transactional processing | Kafka read-process-write boundary is transactional. | External systems are not automatically included. |

### Describe group lag

```bash
bin/kafka-consumer-groups.sh \
  --bootstrap-server "$BOOTSTRAP_SERVERS" \
  --command-config client.properties \
  --describe \
  --group payment-service-v1
```

What it does: shows committed offsets, log-end offsets, and lag by partition for the target consumer group.

Expected output includes columns similar to:

```text
GROUP              TOPIC      PARTITION  CURRENT-OFFSET  LOG-END-OFFSET  LAG
payment-service-v1 orders.v1  0          18423           18510           87
```

What it means: the log-end offset is 87 positions ahead of the committed
offset on partition `0`. Offsets can have gaps, for example in compacted
topics, so treat lag as an offset distance. Use application throughput or
processing-time metrics when you need to estimate how long the consumer
will take to catch up.[^consumer-api]

## Lag diagnosis

| Symptom | Check | Likely cause |
| --- | --- | --- |
| Lag grows on every partition | Consumer throughput and downstream dependencies. | Consumers are slower than producers. |
| Lag grows on one partition | Key distribution and partition traffic. | Hot key or hot tenant. |
| Lag remains after scaling pods | Partition count and assignment. | More pods than useful partitions or repeated rebalances. |
| Consumers rebalance repeatedly | Poll loop, probes, and deployment churn. | Pods restart or exceed poll interval. |
| Lag falls then rises during releases | Deployment strategy. | Rolling updates repeatedly revoke assignments. |

## Replay workflow

Replay means intentionally reading older retained records again. It is useful for rebuilding projections, repairing failed consumers, or validating a new consumer version.

1. Confirm the records are still retained.
2. Decide whether to reuse a group or create a new replay group.
3. Confirm downstream operations are idempotent.
4. Stop consumers in the target group and verify that it has no active members.
5. For an existing group, record the current committed offsets by topic and partition.
6. Preview the reset, review each target offset, then execute the scoped reset.[^group-operations]
7. Monitor lag, errors, and downstream side effects.

### Dry-run offset reset

```bash
bin/kafka-consumer-groups.sh \
  --bootstrap-server "$BOOTSTRAP_SERVERS" \
  --command-config client.properties \
  --group payment-service-replay \
  --topic orders.v1 \
  --reset-offsets \
  --to-earliest \
  --dry-run
```

What it does: previews the offset change without applying it. The earliest
position is bounded by what Kafka still retains. Verify the group, topic,
partitions, and proposed offsets before applying. If retention has removed
the required records, recover them from an upstream source or archive.[^group-operations]

### Execute offset reset

> [!WARNING]
> Resetting changes the restart position for the selected group. Keep
> consumers stopped until you verify the new positions. Replayed records can
> repeat downstream side effects.[^group-operations]

```bash
bin/kafka-consumer-groups.sh \
  --bootstrap-server "$BOOTSTRAP_SERVERS" \
  --command-config client.properties \
  --group payment-service-replay \
  --topic orders.v1 \
  --reset-offsets \
  --to-earliest \
  --execute
```

What it does: moves the selected group offsets so records can be consumed again from the chosen point.

> [!WARNING]
> Never reset offsets for a production group casually. Reprocessing can repeat payments, emails, inventory reservations, or other side effects unless consumers are idempotent.

## Kubernetes operating notes

| Kubernetes behavior | Kafka effect |
| --- | --- |
| Pod restart | Consumer leaves and rejoins the group. |
| Rolling deployment | Partition assignments move during rollout. |
| CPU throttling | Poll loop can slow down and trigger lag. |
| Liveness probe too aggressive | Healthy but slow consumers may be killed. |
| Horizontal Pod Autoscaler | Scaling events can trigger rebalances. |

For long processing, tune consumer poll settings and probes together. A consumer that blocks the poll loop for too long can be treated as unhealthy by Kafka even if the Pod is still running.

## Related links

- Official documentation: [Apache Kafka consumer groups and offsets](https://kafka.apache.org/documentation/)
- Official documentation: [Kafka basic operations](https://kafka.apache.org/44/operations/basic-kafka-operations/)
- [Kafka fundamentals](fundamentals.md)
- [Kafka operations](operations.md)
- [Delivery guarantees and failure handling](delivery-guarantees-and-failure-handling.md)
- [Back to Kafka](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^consumer-api]: [Apache Kafka 4.4 consumer API](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)

[^group-operations]: [Apache Kafka 4.4 consumer group operations](https://kafka.apache.org/44/operations/basic-kafka-operations/)
