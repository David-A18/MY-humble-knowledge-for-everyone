---
type: Troubleshooting Guide
title: Service connectivity failures
description: Isolate Service routing failures across selectors, EndpointSlices, application
  ports, and network enforcement.
tags:
- kubernetes
- troubleshooting
- services
- networking
- endpoint-slices
status: draft
audience: Platform engineers with basic kubectl knowledge
maintainer: unassigned
sources:
- id: debug-service
  title: Debug Services
  resource: https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/
- id: endpoint-slices
  title: EndpointSlices
  resource: https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/#conditions
- id: network-policies
  title: Network Policies
  resource: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- id: internal-traffic-policy
  title: Kubernetes Service internal traffic policy
  resource: https://kubernetes.io/docs/concepts/services-networking/service-traffic-policy/
---

# Service connectivity failures

Use this guide when an in-cluster client cannot reach a Service. If the name does not resolve, start with [DNS resolution](dns-resolution.md). The path to inspect is client → Service address/port → selected endpoint → listening application. Keep the same client identity, namespace, and destination while comparing tests.

## Inspect the declared path

Use a permitted client Pod with `curl` or equivalent already installed. Replace the selector below with the Service's actual selector. Do not install debugging software into a production container just to follow the example.

```bash
kubectl get service <service> -n <namespace> -o yaml
kubectl get pods -n <namespace> -l '<service-selector>' -o wide --show-labels
kubectl get endpointslices.discovery.k8s.io -n <namespace> -l kubernetes.io/service-name=<service> -o yaml
```

What it does: compares the Service's selector, `port`, `targetPort`, and protocol with selected Pods and the published endpoint ports. A named `targetPort` must resolve to the intended named container port. A declared `containerPort` does not start a listener.[^debug-service]

Inspect every matching EndpointSlice; a Service can have several, including separate address families. Check endpoint addresses, target references, `ready`, `serving`, and `terminating`. Selectorless Services require a separately managed endpoint path.[^endpoint-slices]

For Pod-backed endpoints, `serving` reflects the Pod's Ready condition.
`terminating` becomes true when deletion starts. Normally `ready` reflects
an endpoint that is serving and has not begun termination. When the Service
sets `spec.publishNotReadyAddresses: true`, `ready` is published as true
regardless of Pod readiness. Check the Pod's Ready condition before treating
that EndpointSlice value as evidence that the application is ready.[^endpoint-slices]

During a rollout, Service proxies normally skip terminating endpoints.
If every available endpoint is terminating, a proxy may still use an
endpoint marked both `serving` and `terminating`. Compare the conditions
across all slices before concluding that a terminating Pod has stopped
receiving Service traffic.[^endpoint-slices]

### Match each endpoint to its resolved port

For example, a Service can expose port `80` with `targetPort: http`
while old Pods declare `http` as `8080` and new Pods declare it as
`9090`. Kubernetes can publish the two port numbers in separate
EndpointSlices for the same Service.[^debug-service][^endpoint-slices]

When comparing a Service request with a direct endpoint request, take
the IP and corresponding port from the same EndpointSlice. Test the old
endpoint on `8080` and the new endpoint on `9090`, using the application's
documented health path. A shared Service port does not imply a shared
backend port during the rollout.[^endpoint-slices]

### Check for node-local routing

If the Service works from some Pods but fails from others, compare the
failing client's node with endpoint placement. Substitute the namespaces,
client Pod, and Service names.[^endpoint-slices][^internal-traffic-policy]

```bash
kubectl get pod client -n client-app -o wide
kubectl get service api -n app -o yaml
kubectl get endpointslices.discovery.k8s.io -n app -l kubernetes.io/service-name=api -o yaml
```

If `spec.internalTrafficPolicy` is `Local`, compare the client's node
with each endpoint's `nodeName` and conditions. A client on a node with
no eligible local endpoint has no Service backends, even when other
nodes have ready endpoints. If the policy is `Cluster`, continue with
the request comparison below and check the Service ports and network
path.[^internal-traffic-policy][^endpoint-slices]

## Compare the same request at two layers

These commands send application requests. Use a safe read-only health path with no side effects and the correct protocol; `8080` and `/health` are illustrative.

```bash
kubectl exec <client-pod> -n <client-namespace> -c <client-container> -- curl --max-time 5 http://<service>.<namespace>:<service-port>/health
kubectl exec <client-pod> -n <client-namespace> -c <client-container> -- curl --max-time 5 http://<pod-ip>:8080/health
```

What it does: compares the Service path with a direct endpoint request from the same source. Expected success is the application's documented health response. Preserve any required Host header or TLS server name; virtual hosting and authorization can make the two URLs behave differently.

| Observation | Narrow the investigation |
| --- | --- |
| No selected Pods | Selector, namespace, controller replica count. |
| Pods exist but endpoints are unavailable | Readiness, termination, readiness gates, and named-port resolution. |
| Endpoint IP refuses connection | Application listener, bind address, port, or crash. |
| Endpoint and Service both time out | Source egress, destination ingress, CNI routing, node health. |
| Endpoint works but Service IP fails | Service ports/protocol, traffic policies, kube-proxy or the CNI's Service implementation. |

A NetworkPolicy-enforcing implementation must allow both applicable source egress and destination ingress. Policies in Kubernetes have effect only when supported by the network implementation. Compare permitted and denied identities; do not remove all policies to diagnose one connection.[^network-policies]

## Recovery and verification

Correct the smallest evidenced problem in the owning configuration. Re-test from the original client and across the affected node boundary. A successful `kubectl port-forward` is useful for application inspection but does not validate normal Service routing or NetworkPolicy behavior. Remove any temporary diagnostic resources you created; these inspection commands create none.

## Evidence and scope

Source review: 2026-10-29. Commands are adaptable diagnostic examples; replace angle-bracket placeholders before running. Record client/server and controller versions during reproduction. Keep diagnostic logs private and redact credentials, customer data, and internal addresses before sharing.

The [local deployment lab](../../../examples/kubernetes/local-deployment-learning-path/README.md)
verified in kind that two ready Pods with the same named port appeared in
EndpointSlices with their respective ports, `8080` and `9090`. The assertion
checked EndpointSlice metadata. HTTP requests in the lab used a separate
Service, and node-local routing was outside the fixture's scope.
[Passing GitHub Actions run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/51403806600/job/158829826569)

## Related routes

- [Gateway route and TLS failures](gateway-route-and-tls.md) — inspect the external entry path.
- [Manifest regression lab](../applications-and-tools/manifest-validation/regression-lab-and-ci.md) — reproduce a wrong target port locally.
- [Back to troubleshooting](index.md)
- [Back to Kubernetes](../index.md)

[^debug-service]: [Debug Services](https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/)
[^endpoint-slices]: [EndpointSlices](https://kubernetes.io/docs/concepts/services-networking/endpoint-slices/#conditions)
[^network-policies]: [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)

[^internal-traffic-policy]: [Kubernetes Service internal traffic policy](https://kubernetes.io/docs/concepts/services-networking/service-traffic-policy/).
