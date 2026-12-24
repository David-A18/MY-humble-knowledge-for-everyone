---
type: "Explanation"
title: "Kafka operations"
description: "Use this page to operate Kafka by watching the signals that usually explain reliability, performance, and consumer health."
tags: [databases, kafka, operations]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: kafka-group-positions
    title: Apache Kafka 4.2 consumer position checks
    resource: https://kafka.apache.org/42/operations/basic-kafka-operations/#checking-consumer-position
  - id: kafka-broker-metrics
    title: Apache Kafka 4.2 monitoring metrics
    resource: https://kafka.apache.org/42/operations/monitoring/
---

# Kafka operations

## Purpose

Use this page to operate Kafka by watching the signals that usually explain reliability, performance, and consumer health.

## Operational signals

| Signal | What to check | Why it matters |
| --- | --- | --- |
| Consumer lag | Lag by group, topic, and partition. | Shows whether consumers are keeping up. |
| Under-replicated partitions | `UnderReplicatedPartitions` counts partitions with fewer in-sync replicas than assigned replicas.[^kafka-broker-metrics] | Check whether replicas are catching up after a broker restart or staying out of sync. |
| Partitions below minimum ISR | `UnderMinIsrPartitionCount` counts partitions below their minimum in-sync replica setting.[^kafka-broker-metrics] | Check this alongside under-replication to see whether partitions are below the configured threshold. |
| Request latency | Produce, fetch, and metadata latency. | Reveals broker, storage, or network pressure. |
| Disk usage | Broker log volume and retention. | Full disks can stop brokers. |

## Common troubleshooting sequence

1. Identify the affected topic and consumer group.
2. Check whether lag is isolated to one partition or spread across many.
3. Review consumer errors, retries, and downstream dependency latency.
4. Check broker health, partition leadership, and replication status.
5. Confirm recent deployment, schema, partition-count, or retention changes.

### Compare consumer position across partitions

Use the Apache Kafka shell tools on a host that can reach the cluster.
Replace the example endpoint and group with the ones you intend to
inspect.[^kafka-group-positions]

```bash
bin/kafka-consumer-groups.sh --bootstrap-server localhost:9092 \
  --describe --group orders-worker
```

Compare `CURRENT-OFFSET`, `LOG-END-OFFSET`, and `LAG` by partition at two
points in time. If lag grows on one partition while others keep up, check
the member assigned to that partition and the work it handles. If it grows
across partitions, compare group behavior with shared downstream and broker
signals. To check for recent member changes, use the same command with
`--members --verbose` to see the assignments at the time of inspection.[^kafka-group-positions]

### Check group state and the member assigned to a lagging partition

For the same group, inspect its state and then list member assignments.
The commands are read-only.[^kafka-group-positions]

```bash
bin/kafka-consumer-groups.sh --bootstrap-server localhost:9092 \
  --describe --group orders-worker --state
bin/kafka-consumer-groups.sh --bootstrap-server localhost:9092 \
  --describe --group orders-worker --members --verbose
```

If the group is rebalancing, repeat the inspection when it settles before
attributing lag to a member. For example, if lag grows on partition 7 of `orders` and
the verbose output assigns it to `worker-2`, check that member's logs and
processing metrics for the same interval. A group can be `Stable` while
that partition falls behind. A connected member with zero partitions is
also possible, so check the assignment before adding more consumers.[^kafka-group-positions]

To practice these checks against a local broker, use the
[data aggregation lab](../../../examples/cross-topic-guides/data-aggregation/README.md).

## Recovery habits

- Scale consumers only when there are enough partitions to use them.
- Avoid resetting offsets until you understand the replay impact.
- Keep dead-letter handling explicit for events that cannot be processed safely.
- Monitor broker storage before retention changes or traffic spikes.

## Related links

- [Kafka fundamentals](fundamentals.md)
- [Topic and event design](topic-and-event-design.md)
- [Amazon MSK](../../cloud/aws/databases/amazon-msk.md)
- [Apache Kafka documentation](https://kafka.apache.org/documentation/)
- [Back to Kafka index](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^kafka-group-positions]: [Apache Kafka 4.2 consumer position checks](https://kafka.apache.org/42/operations/basic-kafka-operations/#checking-consumer-position)
[^kafka-broker-metrics]: [Apache Kafka 4.2 monitoring metrics](https://kafka.apache.org/42/operations/monitoring/)
