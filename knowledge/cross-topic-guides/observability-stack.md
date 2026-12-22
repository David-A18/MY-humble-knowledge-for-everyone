---
type: "Explanation"
title: "Observability stack"
description: "Describe the monitoring, logging, tracing, and alerting capabilities needed for cloud and Kubernetes operations."
tags: [cross-topic-guides, observability-stack]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: otel-collector-config
    title: OpenTelemetry Collector configuration
    resource: https://opentelemetry.io/docs/collector/configuration/
  - id: otel-collector-debug
    title: OpenTelemetry Collector troubleshooting
    resource: https://opentelemetry.io/docs/collector/troubleshooting/
---

# Cross-topic observability architecture

## Purpose

Connect application instrumentation, Kubernetes collection, AWS telemetry, backends, alerts, and operations.

Sources reviewed: 2026-10-29. See the [validation record](../../governance/archive/knowledge-base-audit.md) for executed checks and unexecuted runtime labs.

## Reference flow

```mermaid
flowchart LR
  A[Application metrics logs traces] --> C[Collectors]
  K[Kubernetes node and object signals] --> C
  W[AWS service telemetry] --> B[Storage and query backends]
  C --> B
  B --> D[Dashboards and investigation]
  B --> R[Alert routing and SLO evaluation]
  E[eBPF and network tools] --> D
```

Separate collection from retention/querying. Prometheus-compatible metrics, log storage, and trace backends have different data models and scaling costs. Grafana can correlate supported data sources; the OpenTelemetry Collector is a pipeline component rather than a mandatory backend.

## Design decisions

| Decision | Define before rollout |
| --- | --- |
| User outcomes | SLIs, SLOs, error budget, and actionable alert owners. |
| Collection | SDKs, node agents, gateways, cloud integrations, coverage gaps. |
| Data protection | Payload/label redaction, access scope, encryption, retention. |
| Reliability | Queues, retries, loss/backpressure, failover, pipeline alerts. |
| Cost | Cardinality, sampling, ingestion, indexing, retention, cross-region transfer. |
| Operations | Tool ownership, pinned versions, upgrades, runbooks, recovery tests. |

## AWS and Kubernetes

Combine workload signals with EKS control-plane logs where enabled and relevant CloudWatch service metrics/logs. Configure access through the chosen workload identity; granting telemetry permissions is separate from granting application data access. Avoid exporting the same stream through multiple collectors without an intentional duplication strategy.

Use [IRSA/Pod Identity guidance](eks-workload-identity.md) for AWS permissions, [Kubernetes observability](../kubernetes/observability/index.md) for detailed signals/tool selection, and [collector patterns](../kubernetes/observability/telemetry-aggregation.md) for node/gateway topology.

## Validation and failures

Generate a synthetic user request, locate its supported metrics/logs/traces, check timestamps and source revision, and trigger a controlled alert. Break a collector/backend connection and prove the pipeline reports loss, queueing, or delayed export. A green collector Pod is insufficient.

Choose Pixie/eBPF when supported low-level visibility answers a specific debugging question. Keep application propagation and business instrumentation for context those tools cannot infer. Establish a redacted support bundle and an alert-to-runbook path before onboarding production services.

### Follow a synthetic trace through the Collector

In a disposable Collector that receives only synthetic telemetry, add a
`debug` exporter to the same traces pipeline as the backend exporter.
Check the exporter list under `service.pipelines.traces`. Defining an
exporter under `exporters` alone leaves it inactive.[^otel-collector-config]

Send a synthetic request with a known trace ID and look for the matching
trace in the debug output. If it is absent, check the receiver endpoint and
protocol, then inspect the processors for filtering or sampling. If it
appears in debug output but the backend query has no result, check the
backend exporter's logs and destination settings, then check the backend
query's time window and scope. The debug output verifies the trace reached
that exporter in the Collector.[^otel-collector-debug]

## Related links

- [OpenTelemetry Collector](https://opentelemetry.io/docs/collector/)
- [CloudWatch](https://docs.aws.amazon.com/cloudwatch/)
- [EKS control-plane logging](https://docs.aws.amazon.com/eks/latest/userguide/control-plane-logs.html)
- [Cloud](../cloud/index.md)
- [AWS](../cloud/aws/index.md)
- [Kubernetes](../kubernetes/index.md)
- [Observability fundamentals](../kubernetes/observability/fundamentals-and-signals.md)
- [Pixie](../kubernetes/observability/pixie-architecture-and-queries.md)
- [Back to parent index](index.md)
- [Back to root index](../../README.md)

[^otel-collector-config]: [OpenTelemetry Collector configuration](https://opentelemetry.io/docs/collector/configuration/)
[^otel-collector-debug]: [OpenTelemetry Collector troubleshooting](https://opentelemetry.io/docs/collector/troubleshooting/)
