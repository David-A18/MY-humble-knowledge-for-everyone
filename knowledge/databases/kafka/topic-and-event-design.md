---
type: "Explanation"
title: "Topic and event design"
description: "Use this page to design Kafka topics and events that are understandable, replayable, and operable."
tags: [databases, kafka, topic-and-event-design]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: kafka-topic-operations
    title: Apache Kafka 4.2 basic operations
    resource: https://kafka.apache.org/42/operations/basic-kafka-operations/#modifying-topics
  - id: kafka-topic-configs
    title: Apache Kafka 4.2 topic configuration
    resource: https://kafka.apache.org/42/configuration/topic-configs/
---

# Topic and event design

## Purpose

Use this page to design Kafka topics and events that are understandable, replayable, and operable.

## Topic design checklist

| Decision | Guidance | Risk if ignored |
| --- | --- | --- |
| Event boundary | Model one business fact per event. | Consumers receive ambiguous or overloaded data. |
| Key | Choose a key that matches ordering needs. | Related events may be processed out of order. |
| Partitions | Start from throughput and consumer parallelism needs. | Too few limits scaling; too many increases cost and complexity. |
| Retention | Set retention from replay and compliance needs. | Data disappears before consumers can recover. |
| Schema | Version event contracts intentionally. | Producers and consumers break each other silently. |

### Check ordering before adding partitions

When a producer chooses the partition by taking a key hash modulo the
partition count, adding partitions can change where it writes future
records for the same key. Kafka leaves existing records in their original
partitions.[^kafka-topic-operations]

For example, with a producer using this rule, a key with hash 11 maps to
partition 3 with four partitions and partition 5 with six. A consumer that
needs all events for that key in order now has to account for records in
both partitions. Before increasing the count, compare the actual
producer routing before and after the change. Plan a controlled cutover
if consumers depend on per-key order across the change.[^kafka-topic-operations]

## Event contract habits

- Include stable identifiers, timestamps, event type, schema version, and producer name.
- Treat events as immutable facts.
- Add fields compatibly when possible.
- Avoid making consumers depend on undocumented producer internals.

## Delivery and replay

Match the cleanup policy to what the consumer must rebuild. With
`cleanup.policy=delete`, Kafka removes old segments according to retention
time or size. Use this policy with limits sized for the history you need
to replay. Compaction retains the latest value for each key, subject to
tombstone handling. With both policies enabled, Kafka compacts retained
segments and can delete older segments. Check the effective topic settings
before promising a replay window or a complete event history.[^kafka-topic-configs]

> [!IMPORTANT]
> At-least-once processing can produce duplicate side effects unless the consumer uses idempotency keys, transactions, or another duplicate-safe design.

## Related links

- [Kafka fundamentals](fundamentals.md)
- [Kafka operations](operations.md)
- [Apache Kafka documentation](https://kafka.apache.org/documentation/)
- [Back to Kafka index](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^kafka-topic-operations]: [Apache Kafka 4.2 basic operations](https://kafka.apache.org/42/operations/basic-kafka-operations/#modifying-topics)
[^kafka-topic-configs]: [Apache Kafka 4.2 topic configuration](https://kafka.apache.org/42/configuration/topic-configs/)
