# Telemetry lab files

Run commands from the repository root. The [tutorial](../../../knowledge/kubernetes/observability/collector-lab.md) explains setup, expected output, troubleshooting, security and cleanup.

- `collector.yaml`: digest-pinned gateway with batching, a ten-request memory queue and sixty-second retry budget.
- `backend.yaml`: separate diagnostic Collector with detailed span output.
- `send-span.py`: standard-library synthetic OTLP sender; checks partial rejection and does not retry.
- `test-sender.py`: mocked receiver acceptance, rejection and connection-failure checks.
- `lab-versions.json`: checksum-pinned kind/kubectl, node image and Collector image digest.
- [Current runtime evidence](pod-outage-evidence.json): twelve passed assertions for backend Pod deletion/replacement and all delivery/drop/recovery/cleanup cases.
- [Earlier runtime evidence](runtime-evidence.json): ten assertions for the previous selector-based implementation.
- `validate-lab.py`: creates a private kind cluster, checks downstream delivery, backend Pod deletion/replacement, retry expiry, gateway outage/recovery and cleanup.

```bash
python examples/kubernetes/observability/test-sender.py
python examples/kubernetes/observability/validate-lab.py --report /tmp/collector-report.json
```

What it does: runs sender contracts, then the actual disposable runtime lab. Install the versions in the tutorial first. The runtime prints a JSON report even on failure. It never selects an existing kubeconfig or cluster, and uses synthetic data only. The outage guard rejects a running backend and requires deletion before each outage span. Earlier synthetic backend logs are retained by the runner across Pod replacement. Debug logs are diagnostic evidence; no durable backend is included.

[CI workflow](../../../.github/workflows/collector-delivery-lab.yml) | [Back to series](../../../knowledge/kubernetes/observability/index.md) | [Back to root](../../../README.md)
