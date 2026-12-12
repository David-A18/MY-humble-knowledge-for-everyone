# Single-partition aggregation example

Run from the repository root using the [tutorial](../../../knowledge/cross-topic-guides/kubernetes-data-aggregation.md).

- `aggregate.py`: atomic deduplication, event-time windows and explicit late records.
- `consume.py`: commits each processed partition's next offset after saving SQLite state; rebuilds failed retryable clients without restarting Python.
- `test_aggregate.py` and `test_consume.py`: seven offline event-time/replay/commit-order/recovery contracts.
- `kafka.yaml`: digest-pinned, single-broker teaching deployment with a dedicated data PVC.
- `consumer.yaml`: one state-writing consumer and its separate SQLite PVC.
- `Dockerfile` and `requirements.txt`: digest-pinned Python base and hash-pinned client wheel.
- `lab-client.py`: synthetic producer, remote group/log positions and read-only state inspection.
- `crash-after-state.py`: lab-only exit 73 after saving the crash event, before committing its Kafka offset.
- [Recorded runtime evidence](runtime-evidence.json): eleven passed assertions, final state and offsets, source revision and workflow URL.
- `lab-versions.json` and `validate-lab.py`: pinned tools and an isolated kind runtime test.

```bash
python examples/cross-topic-guides/data-aggregation/test_aggregate.py
python examples/cross-topic-guides/data-aggregation/test_consume.py
python examples/cross-topic-guides/data-aggregation/validate-lab.py --report /tmp/kb-aggregation-report.json
```

What it does: runs the offline contracts, then eleven actual runtime assertions for delivery, duplicate/late input, consumer replacement, broker outage/recovery, the state/offset crash gap, replay and complete cleanup. Install the tutorial's prerequisites first. The runner creates a private kubeconfig/context and never selects an existing cluster.

Both PVCs use the disposable cluster's default StorageClass. Single-node broker/state storage is unreplicated and is destroyed with the kind node. Do not scale state writers or reuse this plaintext lab as a production deployment.

[Runtime workflow](../../../.github/workflows/kafka-aggregation-lab.yml) | [Back to examples](../README.md) | [Back to root](../../../README.md)
