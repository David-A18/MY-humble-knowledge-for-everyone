---
type: "Explanation"
title: "Kafka fundamentals"
description: "Use this page to understand the core Kafka mental model before designing producers, consumers, or AWS streaming architectures."
tags: [databases, kafka]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: kafka-42-introduction
    title: Apache Kafka 4.2 introduction
    resource: https://kafka.apache.org/42/getting-started/introduction/
  - id: kafka-42-producer-config
    title: Apache Kafka 4.2 producer configuration
    resource: https://kafka.apache.org/42/configuration/producer-configs/
  - id: kafka-42-consumer
    title: Apache Kafka 4.2 Java consumer reference
    resource: https://kafka.apache.org/42/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html
---

# Kafka fundamentals

## Purpose

Use this page to understand the core Kafka mental model before designing producers, consumers, or AWS streaming architectures.

## What Kafka does

Apache Kafka stores streams of records in partitioned logs. Producers append
records, brokers replicate and serve partitions, and consumers track a position
for each partition they read.[^kafka-42-introduction][^kafka-42-consumer]

Kafka is useful when several systems need to react to the same facts at different speeds without the producer knowing every consumer.

## Core concepts

| Concept | Meaning | Why it matters |
| --- | --- | --- |
| Record | One event with a key, value, timestamp, and metadata. | It is the unit producers write and consumers read. |
| Topic | Named append-only log split into partitions. | It organizes related events and retention policy. |
| Partition | Ordered shard of a topic. | It controls ordering, parallelism, and broker distribution. |
| Broker | Kafka server that stores partitions and serves clients. | More brokers can increase capacity and resilience. |
| Producer | Client that writes records to topics. | The Java producer's default partitioning logic can use the key to choose a partition.[^kafka-42-producer-config] |
| Consumer group | Consumers sharing work for a topic. | Each partition is consumed by one group member at a time. |
| Offset | Record identifier within one partition. | A committed consumer offset records where consumption should resume.[^kafka-42-consumer] |

## Component model

```text
producer
  -> topic
  -> partition leader on broker
  -> follower replicas
  -> consumer group
  -> offset commits
```

Each component affects a different design concern: producer settings affect durability, partitions affect ordering and parallelism, brokers affect availability, and consumers affect processing guarantees.

## Message flow

1. A producer serializes an event and sends it to a topic.
2. The producer selects a partition. With the Java producer's default
   partitioning and a key, the selection uses the key unless configured to
   ignore it.[^kafka-42-producer-config]
3. The partition leader appends the record to the log.
4. Followers replicate the record.
5. Consumers fetch records. Applications that manage their own commits can
   commit the next offset after completing processing.[^kafka-42-consumer]

### Event example

```json
{
  "eventId": "7e858f8f-9337-44d1-91fb-9038d56653a6",
  "eventType": "OrderCreated",
  "eventVersion": 1,
  "occurredAt": "2026-07-18T09:30:00Z",
  "data": {
    "orderId": "ORD-7842",
    "customerId": "CUST-52",
    "total": 149.99
  }
}
```

What it does: records a fact that happened. Consumers such as payment, inventory, notification, and analytics can process it independently.

## Design reminders

- Define the entity whose events need a common order. For an order lifecycle,
  use the order ID as the key with a partitioning policy that keeps those
  records together. Kafka's ordering guarantee is per partition.[^kafka-42-introduction][^kafka-42-producer-config]
- In an ordinary consumer group, the number of subscribed partitions bounds
  how many group members can work in parallel. Use another group when a
  separate application needs its own read progress.[^kafka-42-consumer]
- Kafka retains records according to topic settings. Check the available
  offset range before planning a replay.[^kafka-42-introduction][^kafka-42-consumer]

## Worked example

Suppose a Java consumer finishes processing offset 42 in a partition and
commits offset 43. If it restarts before committing additional progress, it
resumes at position 43. If there is no record at 43, it gets the next available
record. Compare the current position and the committed position when
investigating records that reappear after a restart.[^kafka-42-consumer]

## Related links

- [Apache Kafka documentation](https://kafka.apache.org/documentation/)
- [Topic and event design](topic-and-event-design.md)
- [Consumer groups, lag, and replay](consumer-groups-lag-and-replay.md)
- [Delivery guarantees and failure handling](delivery-guarantees-and-failure-handling.md)
- [Kafka operations](operations.md)
- [Back to Kafka index](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^kafka-42-introduction]: [Apache Kafka 4.2 introduction](https://kafka.apache.org/42/getting-started/introduction/)
[^kafka-42-producer-config]: [Apache Kafka 4.2 producer configuration](https://kafka.apache.org/42/configuration/producer-configs/)
[^kafka-42-consumer]: [Apache Kafka 4.2 Java consumer reference](https://kafka.apache.org/42/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html)
