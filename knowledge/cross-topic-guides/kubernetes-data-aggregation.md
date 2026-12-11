---
type: Tutorial
title: Kafka data aggregation on Kubernetes
description: Calculate minute-level order totals while handling duplicates, late events,
  and restarts.
tags:
- cross-topic-guides
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: kafka-docker-guide
  resource: https://kafka.apache.org/40/getting-started/docker/
  title: Kafka Docker guide
- id: kafka-delivery-semantics
  resource: https://kafka.apache.org/40/design/design/
  title: Kafka delivery semantics
- id: kafka-python-consumer
  resource: https://kafka-python.readthedocs.io/en/2.2.15/apidoc/KafkaConsumer.html
  title: kafka-python consumer
- id: kafka-python-producer
  resource: https://kafka-python.readthedocs.io/en/2.2.15/apidoc/KafkaProducer.html
  title: kafka-python 2.2.15 producer
- id: sqlite-transactions
  resource: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-controlling-transactions
  title: Python 3.13 SQLite transaction control
- id: persistent-volumes
  resource: https://kubernetes.io/docs/concepts/storage/persistent-volumes/
  title: Kubernetes persistent volume claims and reclaim policy
- id: client-errors
  resource: https://github.com/dpkp/kafka-python/blob/2.2.15/kafka/errors.py
  title: kafka-python 2.2.15 error classification
---

# Kafka data aggregation on Kubernetes

A data aggregator combines individual events into useful totals. In this lab,
a Kafka consumer counts orders and sums their prices by region and minute.
You will restart it, stop its broker, and force a crash after saving state to
check whether replay changes those totals.[^kafka-delivery-semantics]

## Start with the small example

From the **repository root**, use Python 3.13 and a fresh, dedicated database:

~~~bash
python examples/cross-topic-guides/data-aggregation/aggregate.py --db /tmp/kb-orders.sqlite < examples/cross-topic-guides/data-aggregation/events.jsonl
~~~

What it does: processes five synthetic records without Kafka. The two accepted
orders in minute zero total 350 cents; a repeated ID adds nothing. An order in
minute two advances the watermark, so a later-arriving minute-zero order is
recorded as late. Reusing the database deliberately keeps earlier state.

| Window start | Accepted count | Total cents | Finalized after all five records |
| --- | --- | --- | --- |
| 0 seconds | 2 | 350 | Yes |
| 120 seconds | 1 | 400 | No |

The expected watermark is 90 seconds, with one late event. These are the
example's rules, implemented in
[the state engine](../../examples/cross-topic-guides/data-aggregation/aggregate.py).
A **watermark** is this engine's estimate of how far event time has progressed:
maximum observed timestamp minus thirty seconds. It does not consult the clock.

## Understand the state boundary

~~~mermaid
flowchart LR
  P[Synthetic producer] --> K[Kafka orders partition 0]
  K --> C[One consumer]
  C --> S[SQLite: seen IDs, totals, late records]
  S --> O[Commit next Kafka offset]
  X[Crash before offset commit] --> R[Replay same event]
  R --> S
~~~

What it does: shows the two separate commits. SQLite atomically saves the event
ID and its aggregate update. Only afterward does the consumer commit the next
Kafka offset for that processed partition. A crash between those commits leaves
an event to replay. The saved ID lets this engine recognize it and preserve the
total.[^sqlite-transactions][^kafka-python-consumer]

Kafka offsets identify log positions. The committed offset is the **next**
record to consume, so processing offset 6 commits 7. The consumer explicitly
commits message.offset + 1; committing all fetched positions could skip work
that has not been processed.[^kafka-python-consumer]

This is application deduplication for matching IDs in the retained SQLite state.
It does not create one transaction spanning Kafka and every downstream effect.
Kafka's documentation distinguishes transactions within Kafka from coordinated
writes to external systems.[^kafka-delivery-semantics]

## Run the Kubernetes lab

Use Docker, Python 3.13, kind 0.30.0, kubectl 1.34.1 and PyYAML 6.0.2. The runner
creates its own kind cluster, kubeconfig and explicit context. A default
StorageClass in that cluster provisions two claims: broker data and aggregate
state. A claim can outlive a Pod; its reclaim policy and storage provider govern
what happens when the claim is deleted.[^persistent-volumes]

For Linux amd64, choose an empty tool directory and run from the repository root:

~~~bash
python examples/kubernetes/applications-and-tools/manifest-validation/install-tools.py --directory /tmp/kb-aggregation-tools --versions examples/cross-topic-guides/data-aggregation/lab-versions.json
export PATH="/tmp/kb-aggregation-tools:$PATH"
python -m pip install PyYAML==6.0.2
python -m pip install --require-hashes -r examples/cross-topic-guides/data-aggregation/requirements.txt
python examples/cross-topic-guides/data-aggregation/test_aggregate.py
python examples/cross-topic-guides/data-aggregation/test_consume.py
python examples/cross-topic-guides/data-aggregation/validate-lab.py --report /tmp/kb-aggregation-report.json
~~~

What it does: installs checksum-pinned tools and the pinned client, runs seven
local contract tests, then builds the consumer image and executes the disposable
cluster test. The tests use temporary SQLite state and a fake Kafka consumer;
the runner uses an actual broker, group offsets, Pods and persistent volumes.
Expect status: passed and eleven true runtime checks.

The broker is a single combined broker/controller with one orders partition
and replication factor one. Both the Kafka image and Python base image have
content digests; the client wheel has a SHA-256 pin. A successful producer send
waits for its broker acknowledgement. A single replica provides no replica
redundancy, even with acks=all.[^kafka-docker-guide][^kafka-python-producer]

## Follow the assertions

| Scenario | Evidence the runner requires |
| --- | --- |
| Initial delivery | Fixture occupies offsets 0 through 4; group commits 5; exact totals, watermark, seen IDs and late count match. |
| Broker stopped | Broker Pod is gone; a bounded producer call reports an expected Kafka availability failure; saved aggregates stay unchanged. |
| Broker restored | A different broker Pod retains the log and group position through its PVC. |
| Delivery resumes | The same consumer Pod and container process a fresh event at offset 5 and commit 6. |
| Consumer Pod replacement | A different Pod UID reads the same state and group position. |
| Forced crash | A dedicated one-shot consumer saves crash at offset 6, then exits with code 73 before committing that offset. SQLite contains its update; Kafka still reports committed 6 and log end 7. |
| Crash recovery | Normal consumer replays the event, reports duplicate, commits 7 and leaves the saved totals unchanged. |
| Full fixture replay | Five more records reach offsets 7 through 11; committed position becomes 12; totals and late count stay unchanged. |
| Cleanup | Namespace, both claims, their local volumes, kind cluster and node containers are removed. |

The final aggregate has 350 cents in minute zero and 1,700 cents across three
accepted events in minute two. It retains one late record and a watermark of
110 seconds. The
[crash helper](../../examples/cross-topic-guides/data-aggregation/crash-after-state.py)
is lab-only: it exits immediately after the state engine returns from a
committed transaction, before the existing consumer's offset commit.

On retryable Kafka errors or a failed group commit, the sample closes the client
with auto-commit disabled, waits one second, and creates a fresh client in the
same Python process. It resumes from the broker-committed position using the
saved SQLite state. Non-retryable Kafka failures and invalid input remain fatal.
The fixed delay is a small lab policy; production retry budgets and backoff need
separate design.[^kafka-python-consumer][^client-errors]

## Input rules and operational limits

Each event has a globally unique, nonempty string id, a nonnegative integer
Unix-seconds ts, a nonempty region, and integer amount_cents. The engine
uses sixty-second tumbling windows. Once a window's end is at or behind its
watermark, a new event for that window is stored as late instead of changing
its total. Repeated IDs with identical content are duplicates; conflicting
reuse of an ID raises an error. These are this example's business rules.

Invalid JSON, invalid input or a conflicting ID stops the consumer before its
offset commit. Review and quarantine the input before restarting; the example
has no automatic dead-letter path. It retains deduplication IDs and aggregates
indefinitely. Production design needs bounded retention, idle-input behavior,
future-timestamp validation, state migration and partition ownership. A bad
future timestamp can move the watermark ahead of real traffic.

Keep one state-writing consumer in this lab. Do not scale it as a shortcut to
parallel processing: additional consumers need deliberate partition/state
ownership. ReadWriteOnce describes volume attachment to a node; it does not
by itself guarantee a single writer.[^persistent-volumes]

## Troubleshooting and cleanup

| Symptom | Check or recovery |
| --- | --- |
| Claim stays Pending | Inspect its events and the default StorageClass/provisioner in the disposable cluster. |
| Broker fails to start | Read broker logs and volume permissions; retain the pinned image and combined-role configuration. |
| Consumer cannot connect | Check broker readiness, advertised Service address, DNS and Pod events. |
| Crash test gets another exit code | Inspect crash-consumer logs; only exit 73 plus the state/offset mismatch proves the intended crash gap. |
| Offsets advance but totals differ | Preserve the JSON report and read-only state snapshot; inspect IDs, timestamps and existing database history. |

Use synthetic input only. This is a plaintext, unauthenticated, single-node
teaching setup. Its claims protect these Pod-restart scenarios; they do not
provide high availability, backup or durability after destruction of the kind
node. Review authentication, transport protection and state recovery separately
before adapting it.[^kafka-docker-guide][^persistent-volumes]

The automated runner cleans up in a finally block and checks node-container
removal. It prints a JSON report even on failure. Retain the report, then remove
only your temporary tool directory and offline database if no longer needed.
If interrupted, delete only the cluster named in that report:

~~~bash
kind delete cluster --name CLUSTER_NAME_FROM_REPORT
~~~

What it does: removes that disposable cluster and its node-local volumes. It is
destructive to this lab's data. Do not substitute an unrelated cluster name.

## Evidence and limits

Official Kafka 4.0, kafka-python 2.2.15, Python 3.13 SQLite and Kubernetes storage
sources reviewed on 2026-12-11. The historical teaching baseline pins Kafka
4.0.0, Kubernetes 1.34.0, kind 0.30.0 and kubectl 1.34.1; it is not a recommendation
to deploy those versions in production. The
[workflow](../../.github/workflows/kafka-aggregation-lab.yml) records
revision-specific execution. The [recorded pull-request run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/48877914198) passed all eleven checks on 2026-12-11. Its [JSON report](../../examples/cross-topic-guides/data-aggregation/runtime-evidence.json) records Python 3.13.18 in both runner and consumer, Docker 28.0.4, and the pinned broker/client and cluster versions. Subsequent revisions require their own workflow results.

The seven local contracts cover event-time/ID behavior, per-message commit
ordering, retryable recovery, and fatal input/authorization errors. Runtime assertions cover one partition, a broker Pod restart and one
abrupt consumer exit. Node/disk loss, multi-broker failover, rebalancing across
multiple state owners, poison-record quarantine, backups and migrations require
separate evidence. No cloud infrastructure is provisioned.

## Related links

- [Runnable aggregation files](../../examples/cross-topic-guides/data-aggregation/README.md)
- [Data aggregation concepts](../databases/data-aggregation.md)
- [Kafka foundations](../databases/kafka/index.md)
- [Collector delivery lab](../kubernetes/observability/collector-lab.md)
- [Back to cross-topic guides](index.md) | [Back to knowledge home](../index.md)

[^kafka-docker-guide]: [Kafka 4.0 Docker image](https://kafka.apache.org/40/getting-started/docker/).
[^kafka-delivery-semantics]: [Kafka 4.0 delivery semantics](https://kafka.apache.org/40/design/design/).
[^kafka-python-consumer]: [kafka-python 2.2.15 consumer](https://kafka-python.readthedocs.io/en/2.2.15/apidoc/KafkaConsumer.html).
[^kafka-python-producer]: [kafka-python 2.2.15 producer](https://kafka-python.readthedocs.io/en/2.2.15/apidoc/KafkaProducer.html).
[^sqlite-transactions]: [Python 3.13 SQLite transactions](https://docs.python.org/3.13/library/sqlite3.html#sqlite3-controlling-transactions).
[^persistent-volumes]: [Kubernetes persistent volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/).

[^client-errors]: [kafka-python 2.2.15 error classification](https://github.com/dpkp/kafka-python/blob/2.2.15/kafka/errors.py).
