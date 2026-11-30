---
type: "Explanation"
title: "Kafka delivery guarantees and failure handling"
description: "Use this guide to choose producer, consumer, retry, and dead-letter patterns that match the real business risk of duplicate, lost, or delayed records."
tags: [databases, kafka]
status: draft
audience: "Engineers designing Kafka producers, consumers, and recovery paths"
maintainer: unassigned
sources:
  - id: apache-kafka-documentation
    resource: https://kafka.apache.org/documentation/
    title: Apache Kafka documentation
  - id: kafka-python-consumer
    resource: https://kafka-python.readthedocs.io/en/master/apidoc/KafkaConsumer.html
    title: kafka-python KafkaConsumer API
  - id: kafka-delivery
    resource: https://kafka.apache.org/44/design/design/
    title: Apache Kafka 4.4 design and delivery semantics
stale_after: 2026-12-19
---

# Kafka delivery guarantees and failure handling

## Purpose

Use this guide to choose producer, consumer, retry, and dead-letter patterns that match the real business risk of duplicate, lost, or delayed records.

Status: Draft
Audience: Engineers designing Kafka producers, consumers, and recovery paths
Page type: Architecture and operations guide
Maintainer: Unassigned
Last substantive review: 2026-09-19
Applicable versions: Apache Kafka current documentation; kafka-python consumer API used by the example
Validation evidence: Source reviewed against official Apache Kafka semantics documentation and kafka-python API documentation; Python example syntax was statically checked in the earlier correction batch
Known limitations: Not executed against a live Kafka broker or consumer group during this review
Next review: After broker-backed example execution or by 2026-12-19

## Components

| Component | Responsibility |
| --- | --- |
| Producer | Serializes records, assigns keys, sends batches, and retries delivery. |
| Broker leader | Appends records to the partition log and acknowledges writes. |
| Follower replicas | Copy partition data for availability. |
| Consumer | Polls records and performs business processing. |
| Offset commit | Records the consumer group's progress. |
| Retry topic | Holds records that should be attempted later. |
| Dead-letter topic | Holds records that could not be processed after bounded attempts. |
| Outbox table | Bridges database transactions and event publication. |

## How failures move through Kafka

```text
producer retry
  -> broker append
  -> consumer poll
  -> side effect
  -> offset commit
```

Each arrow can fail. The safest design decides what happens if the process crashes before or after every step.

## Delivery guarantee choices

| Guarantee | Meaning | Common fit |
| --- | --- | --- |
| At-most-once | A record might be lost, but is not intentionally retried after processing starts. | Low-value telemetry where loss is acceptable. |
| At-least-once | A record is retried until processed, but duplicates can happen. | Most business event consumers with idempotency. |
| Exactly-once within Kafka | Kafka read-process-write can be transactional. | Stream processing that writes back to Kafka. |

> [!IMPORTANT]
> Exactly-once Kafka processing does not make an external payment provider, email service, database, or HTTP API exactly-once. Define the transactional boundary before relying on the label.

### Check what survives a transaction failure

For Kafka-to-Kafka processing, include output records and the consumed
offsets in the same transaction. Use `read_committed` on the downstream
consumer so it only sees committed transactional output.[^kafka-delivery]

| Failure or outcome | Expected observation |
| --- | --- |
| Processing transaction is aborted | The downstream reader does not receive the aborted output. The input group's committed position does not advance because of that transaction. |
| Transaction commits | Both the output and the new input position are committed. |
| The application writes to an external system before the Kafka transaction aborts | The external write follows that system's own rules. Use an idempotency key or coordinate the external write with progress. |

Check these outcomes with synthetic records in a disposable broker before
relying on the guarantee. Assert both the output visibility and the
underlying group's committed position.[^kafka-delivery]

## Producer safety settings

| Setting | Typical production direction | Why |
| --- | --- | --- |
| `acks` | `all` for important records. | Waits for stronger broker acknowledgement. |
| `enable.idempotence` | `true` where supported. | Reduces duplicates from producer retries. |
| `retries` | Enabled with bounded delivery timeout. | Handles transient broker or network failures. |
| `compression.type` | Test `zstd`, `lz4`, or another supported codec. | Reduces network and storage pressure. |
| Key selection | Stable business key. | Preserves ordering within that key. |

### Baseline producer properties

```properties
acks=all
enable.idempotence=true
compression.type=zstd
delivery.timeout.ms=120000
request.timeout.ms=30000
linger.ms=5
```

What it does: starts with safer acknowledgement and retry behavior, then leaves throughput and latency tuning to load tests.

### Manual commit consumer pattern with kafka-python

This example uses `kafka-python` and shows the polling shape for that client. It disables automatic commits so offsets advance only after this loop processes the returned records and calls `commit()`.

```python
from kafka import KafkaConsumer

consumer = KafkaConsumer(
    "orders.v1",
    bootstrap_servers=["localhost:9092"],
    group_id="payment-consumer",
    enable_auto_commit=False,
    auto_offset_reset="earliest",
)

records_by_partition = consumer.poll(timeout_ms=1000, max_records=100)

for _topic_partition, records in records_by_partition.items():
    for record in records:
        headers = dict(record.headers or [])
        event_id = headers.get("event-id")
        process_idempotently(event_id, record.value)

consumer.commit()
```

What it does: commits progress only after processing succeeds. If processing raises an exception before `consumer.commit()`, the offsets are not advanced and the batch can be replayed after restart. If processing succeeds for some records and then fails later in the same batch, those successful side effects can happen again unless `process_idempotently` records a stable event ID or operation ID.

## Consumer failure patterns

| Failure | Symptom | Safer response |
| --- | --- | --- |
| Poison record | Same record fails repeatedly. | Route to a dead-letter topic after bounded retries. |
| Slow dependency | Lag grows and retries amplify traffic. | Add backoff, circuit breaking, and dependency protection. |
| Crash after side effect | Duplicate business action on restart. | Use idempotency keys or an inbox table. |
| Bad schema | Deserialization failures. | Validate compatibility before rollout and isolate bad records. |
| Partition hot spot | One partition stays behind. | Revisit key choice and topic partition strategy. |

## Retry topology

Avoid infinite tight retry loops in the main consumer. A common pattern is:

```text
orders.v1
  -> payment-consumer
  -> payment-retry-5m
  -> payment-retry-1h
  -> payment-dlq
```

What it does: gives transient failures time to recover while preserving a final place for records that need human or automated repair.

## Dead-letter record contents

Include enough information for repair:

- original topic, partition, and offset,
- original key and headers,
- error class and message,
- consumer name and version,
- failed timestamp,
- retry count,
- correlation ID or trace ID,
- original payload or pointer to a secure payload store.

> [!WARNING]
> Do not put secrets, tokens, or sensitive personal data into dead-letter topics unless the topic has the same security controls and retention policy as the source data.

## Transactional outbox

Use a transactional outbox when a service must update its database and publish an event based on that update.

```text
Application transaction
  -> write order row
  -> write outbox row

Publisher or CDC connector
  -> reads outbox row
  -> publishes Kafka event
```

What it does: avoids the unsafe sequence where the database commit succeeds but the Kafka publish fails, or the Kafka publish succeeds but the database commit rolls back.

### Outbox table sketch

```sql
CREATE TABLE outbox_events (
  event_id UUID PRIMARY KEY,
  aggregate_type TEXT NOT NULL,
  aggregate_id TEXT NOT NULL,
  event_type TEXT NOT NULL,
  payload JSONB NOT NULL,
  created_at TIMESTAMPTZ NOT NULL,
  published_at TIMESTAMPTZ
);
```

What it does: stores the event in the same database transaction as the business change so a publisher or CDC connector can publish it later.

## Idempotency checklist

- Include an event ID or operation ID.
- Store processed IDs or enforce unique constraints.
- Use conditional writes where available.
- Make external API calls with provider-supported idempotency keys.
- Keep retry handlers from changing the business meaning of an event.
- Document whether replay is allowed for every topic.

## Related links

- Official documentation: [Kafka producer configuration](https://kafka.apache.org/documentation/#producerconfigs)
- Official documentation: [Kafka design and guarantees](https://kafka.apache.org/documentation/#design)
- [Topic and event design](topic-and-event-design.md)
- [Consumer groups, lag, and replay](consumer-groups-lag-and-replay.md)
- [Kafka operations](operations.md)
- [Back to Kafka](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^kafka-delivery]: [Apache Kafka 4.4 design and delivery semantics](https://kafka.apache.org/44/design/design/)
