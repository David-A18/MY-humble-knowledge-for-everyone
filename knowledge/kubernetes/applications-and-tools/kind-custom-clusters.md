---
type: "Explanation"
title: "kind custom clusters"
description: "Use this page to create local Kubernetes clusters with kind for development, CI, and platform-tooling labs."
tags: [kubernetes, applications-and-tools, kind-custom-clusters]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: kind-nodeport
    title: kind NodePort with port mappings
    resource: https://kind.sigs.k8s.io/docs/user/configuration/#nodeport-with-port-mappings
---

# kind custom clusters

## Purpose

Use this page to create local Kubernetes clusters with `kind` for development, CI, and platform-tooling labs.

## What kind is

`kind` runs local Kubernetes clusters using container nodes. It is useful for local development, CI tests, controller development, and labs that should not require a cloud cluster.

## How it works

`kind` creates Docker containers that act as Kubernetes nodes. It then bootstraps Kubernetes inside those containers, writes a kubeconfig entry, and lets `kubectl` interact with the local cluster like any other Kubernetes cluster.

```text
Docker host
  -> kind node containers
  -> Kubernetes control plane and workers
  -> local kubeconfig context
```

Because the nodes are containers, local image loading and port mapping behave differently from a cloud cluster.

## Common customizations

| Customization | Use it for |
| --- | --- |
| Multi-node topology | Test scheduling, node labels, and control-plane behavior. |
| Extra port mappings | Expose local ingress or services to the host. |
| Extra mounts | Share local files with cluster nodes. |
| Node image version | Test a specific Kubernetes version. |
| Local registry | Use locally built application images without remote pushes. |

## Components

| Component | What it does |
| --- | --- |
| Cluster config file | Describes node roles, ports, mounts, labels, and networking. |
| Node image | Container image that contains the Kubernetes node runtime. |
| Control-plane node | Runs API server, scheduler, controller manager, and etcd. |
| Worker node | Runs workloads scheduled by Kubernetes. |
| Kubeconfig context | Lets `kubectl` target the local cluster. |

## Example

```yaml
kind: Cluster
apiVersion: kind.x-k8s.io/v1alpha4
nodes:
  - role: control-plane
    extraPortMappings:
      - containerPort: 30080
        hostPort: 8080
        listenAddress: "127.0.0.1"
        protocol: TCP
  - role: worker
```

What it does: defines two nodes and forwards host loopback port `8080`
to port `30080` on the control-plane node. For a NodePort Service, set
`spec.ports[].nodePort` to `30080` so it matches the mapping's
`containerPort`. The Service must exist before the host endpoint can
reach it.[^kind-nodeport]

## Related links

- [kind quick start](https://kind.sigs.k8s.io/docs/user/quick-start/)
- [kind configuration](https://kind.sigs.k8s.io/docs/user/configuration/)
- [kind images and local registries](kind-images-and-local-registries.md)
- [kind troubleshooting](../troubleshooting/kind.md)
- [Tooling clusters](tooling-clusters.md)
- [Back to Kubernetes applications and tools](index.md)
- [Back to Kubernetes index](../index.md)
- [Back to root index](../../../README.md)

[^kind-nodeport]: [kind NodePort with port mappings](https://kind.sigs.k8s.io/docs/user/configuration/#nodeport-with-port-mappings)
