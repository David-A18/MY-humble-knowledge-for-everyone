---
type: Tutorial
title: OpenTelemetry Collector delivery and failure lab
description: Observe downstream span delivery, bounded retries, data loss, and gateway recovery.
tags:
- kubernetes
- observability
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: collector-configuration
  resource: https://opentelemetry.io/docs/collector/configuration/
  title: Collector configuration
- id: resiliency
  resource: https://opentelemetry.io/docs/collector/resiliency/
  title: Resiliency
- id: otlp
  resource: https://opentelemetry.io/docs/specs/otlp/
  title: OTLP
- id: exporter-helper
  resource: https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/exporterhelper/README.md
  title: Collector 0.139.0 exporter queue and retry configuration
- id: http-exporter
  resource: https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/otlphttpexporter/README.md
  title: Collector 0.139.0 OTLP HTTP exporter
- id: debug-exporter
  resource: https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/debugexporter/README.md
  title: Collector 0.139.0 debug exporter
- id: http-client
  resource: https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/config/confighttp/README.md
  title: Collector 0.139.0 HTTP client configuration
- id: kubectl-forward
  resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/
  title: kubectl port-forward
- id: service-endpoints
  resource: https://kubernetes.io/docs/concepts/services-networking/service/#endpointslices
  title: Kubernetes Service endpoints
- id: service-proxy-sync
  resource: https://kubernetes.io/docs/reference/networking/virtual-ips/#optimizing-iptables-mode-performance
  title: Service proxy synchronization
- id: pod-termination
  resource: https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination
  title: Pod termination
- id: kubectl-scale
  resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_scale/
  title: kubectl scale
- id: kubectl-wait
  resource: https://kubernetes.io/docs/reference/kubectl/generated/kubectl_wait/
  title: kubectl wait
---

# OpenTelemetry Collector delivery and failure lab

A Collector can accept a span before it reaches the next server. This lab follows
one synthetic request through a gateway to a second Collector, disconnects that
destination, and checks both recovery and data loss.[^otlp][^resiliency]

```text
Python sender -> gateway receiver -> batch -> memory queue -> OTLP HTTP
                                                           -> backend -> debug log
```

What it does: separates receiver acceptance from observable downstream delivery.
The backend is a diagnostic sink that prints spans; it provides no durable trace
storage.[^collector-configuration][^debug-exporter]

## Run the disposable lab

Use Python 3.13, Docker, kind 0.30.0 and kubectl 1.34.1. Run all commands from the
**repository root**. The runner creates its own cluster name, kubeconfig and
explicit context. It does not use your active cluster. The fixed Kubernetes and
Collector images are in [lab versions](../../../examples/kubernetes/observability/lab-versions.json).

For Linux amd64, install the checksum-pinned tools into a new, empty directory:

```bash
python examples/kubernetes/applications-and-tools/manifest-validation/install-tools.py --directory /tmp/kb-collector-tools --versions examples/kubernetes/observability/lab-versions.json
export PATH="/tmp/kb-collector-tools:$PATH"
python examples/kubernetes/observability/test-sender.py
python examples/kubernetes/observability/validate-lab.py --report /tmp/collector-report.json
```

What it does: installs only kind and kubectl, checks the sender against mocked
responses, then exercises real Collectors in a disposable kind cluster. Choose
another empty tool directory if that path exists. The mocks establish the sender
contract; the runtime report establishes delivery and failure observations.
Expect `status: passed` and twelve true checks, including cleanup.

## Follow each failure

The gateway uses a memory limiter and a one-second batch processor. Its OTLP HTTP
exporter appends `/v1/traces` to the backend base URL. The configured queue holds
at most ten requests, with one consumer; each export attempt has a two-second
timeout and a sixty-second retry budget. The recovery window allows a replacement
backend Pod to become ready. These are deliberately small teaching
values. They are not production sizing recommendations.[^collector-configuration][^http-exporter][^exporter-helper]

| Step | Observed result required by the runner |
| --- | --- |
| Healthy pipeline | Sender accepts the response; the backend log contains that span's unique name. |
| Running backend | The outage guard must reject this state before any outage assertion. |
| Backend stopped | Deployment scaled to zero and backend Pods deleted before sending; receiver accepts a new span and gateway logs an actual export retry. |
| Restart within retry budget | The previously accepted span appears in the replacement backend's log without a second send. |
| Backend remains stopped past retry budget | Gateway logs retries and a data drop; archived backend logs have no matching span. |
| Reconnect after expiry | A fresh span arrives; the dropped marker stays absent during the bounded observation. |
| Backend identity | Three distinct Pod UIDs establish the original backend and both replacements. |
| Gateway scaled to zero | Its Pod is deleted and the sender fails through the old forwarding connection. |
| Gateway restored | New forwarding session; a fresh span reaches the backend. |
| Cleanup | Namespace, kind cluster and labeled node containers are gone. |

The runner scales the backend Deployment to zero, waits for Pod deletion, and
checks that no backend Pod exists immediately before each outage span. It
archives the old synthetic debug logs before stopping the backend, then checks
the replacement's logs after recovery. It also rejects a running backend as an
invalid outage precondition.[^kubectl-scale][^kubectl-wait][^pod-termination]

An empty EndpointSlice describes API state. It does not establish that Service
proxy rules have already changed: kube-proxy synchronization can lag the API.
The lab therefore establishes its outage through backend Pod deletion. HTTP
keep-alives remain disabled in the teaching fixture.[^service-endpoints][^service-proxy-sync][^http-client]

A successful OTLP response acknowledges this receiver's acceptance. It does not
prove storage at the final destination. Check `partialSuccess.rejectedSpans` as
well as HTTP status; the sender rejects nonzero rejected counts and does not
retry. The runtime test also waits for the named span at the backend.[^otlp]

## Inspect it manually

Use only a separate disposable cluster and verify your context first. The
commands below use that selected context and create a dedicated namespace.

```bash
kubectl config current-context
kubectl create namespace telemetry-lab
kubectl apply -n telemetry-lab -f examples/kubernetes/observability/backend.yaml
kubectl apply -n telemetry-lab -f examples/kubernetes/observability/collector.yaml
kubectl rollout status deployment/backend -n telemetry-lab --timeout=180s
kubectl rollout status deployment/collector -n telemetry-lab --timeout=180s
kubectl port-forward -n telemetry-lab service/collector 4318:4318 --address=127.0.0.1
```

What it does: creates both Collectors and forwards local port 4318 to the gateway.
Keep forwarding in the foreground. In another terminal at the repository root:

```bash
python examples/kubernetes/observability/send-span.py
kubectl logs -n telemetry-lab deployment/backend
kubectl logs -n telemetry-lab deployment/collector
```

What it does: sends `kb-lab-request`, then inspects downstream output and gateway
diagnostics. Expect the span name in the **backend** log after batching. If a
selected Pod stops, restart port-forwarding after its replacement is ready.
Forwarding alone is not a delivery test.[^kubectl-forward][^debug-exporter]

## Troubleshooting and security

| Symptom | Check or recovery |
| --- | --- |
| Image pull or rollout timeout | Inspect Pod events and registry access; preserve the digest pin. |
| Sender accepted, no backend span | Inspect gateway retry/drop logs, backend readiness, Service selector and EndpointSlices. |
| Failure test delivers immediately | Confirm zero backend replicas and completed Pod deletion before sending; empty EndpointSlices alone do not prove traffic has stopped. |
| Sender connection refused | Check forwarding and gateway readiness; recreate forwarding after a Pod replacement. |
| Retry expires before reconnection | Repeat with the automated runner; do not describe an expired span as buffered recovery. |

Use only synthetic data. Detailed debug logs expose span contents. This fixture
has plaintext receivers and no authentication or persistent queue. Treat it as
an isolated diagnostic setup; production requires a separate security and
capacity design.[^debug-exporter][^collector-configuration][^resiliency]

Stop manual forwarding, verify context again, then delete **only the lab
namespace you created**:

```bash
kubectl delete namespace telemetry-lab --timeout=120s
```

What it does: removes the manual fixture and its in-memory data. The automated
runner performs cleanup in a `finally` block and verifies no cluster node
containers remain. Retain its report before removing your temporary tools and
report files.

## Evidence and limits

Official Service proxy synchronization, Pod termination, kubectl scale/wait and
Collector 0.139.0 retry configuration reviewed on 2026-12-11. The other Collector
and OTLP references retain their 2026-11-30 source review. That historical teaching
baseline is pinned by image digest; it is not a newest-release recommendation.
The runtime uses Kubernetes 1.34.0, kind 0.30.0 and kubectl 1.34.1.
The [earlier run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/46400291633)
passed ten checks for the original Service-selector outage on 2026-11-30.
A [later failure](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/48881707341)
showed the supposed expiry span in the backend log while that test was waiting
for a drop. The current runner replaces that precondition and adds two runtime
guards. The [guarded pull-request run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/48884011239) passed all twelve checks. Its [report](../../../examples/kubernetes/observability/pod-outage-evidence.json) records three distinct backend Pod UIDs, the observed retry-expiry duration, Python 3.13.18 and Docker 28.0.4. The [earlier report](../../../examples/kubernetes/observability/runtime-evidence.json) remains available for the selector-based implementation. The
[workflow](../../../.github/workflows/collector-delivery-lab.yml) checks subsequent
revisions independently.

The test follows traces only. It observes debug output and a bounded absence
window, without proving durable storage or exactly-once delivery. Queue overflow,
loss across an abrupt gateway crash, persistent-queue replay, metrics/logs, TLS,
authentication, load and production capacity remain untested. An in-memory queue
cannot preserve data across process loss.[^resiliency][^exporter-helper]

## Related links

- [Runnable lab files](../../../examples/kubernetes/observability/README.md)
- [Telemetry collection and aggregation](telemetry-aggregation.md)
- [Back to parent index](index.md) | [Back to Kubernetes](../index.md)
- [Back to knowledge home](../../index.md)

[^collector-configuration]: [Collector configuration](https://opentelemetry.io/docs/collector/configuration/).
[^resiliency]: [Collector resiliency](https://opentelemetry.io/docs/collector/resiliency/).
[^otlp]: [OTLP specification](https://opentelemetry.io/docs/specs/otlp/).
[^exporter-helper]: [Collector 0.139.0 exporter queues and retries](https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/exporterhelper/README.md).
[^http-exporter]: [Collector 0.139.0 OTLP HTTP exporter](https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/otlphttpexporter/README.md).
[^debug-exporter]: [Collector 0.139.0 debug exporter](https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/exporter/debugexporter/README.md).
[^http-client]: [Collector 0.139.0 HTTP client settings](https://github.com/open-telemetry/opentelemetry-collector/blob/v0.139.0/config/confighttp/README.md).
[^kubectl-forward]: [kubectl port-forward](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_port-forward/).
[^service-endpoints]: [Service EndpointSlices](https://kubernetes.io/docs/concepts/services-networking/service/#endpointslices).
[^service-proxy-sync]: [Service proxy synchronization](https://kubernetes.io/docs/reference/networking/virtual-ips/#optimizing-iptables-mode-performance).
[^pod-termination]: [Pod termination](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/#pod-termination).
[^kubectl-scale]: [kubectl scale](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_scale/).
[^kubectl-wait]: [kubectl wait](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_wait/).
