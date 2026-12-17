---
type: Tutorial
title: Observe synthetic secret delivery and rotation
description: Exercise ESO refresh, application reload, source-read failure, controller recovery and target lifecycle in a private cluster.
tags: [kubernetes, platform-tooling, secrets, lab]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
- id: fake-provider
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/provider/fake.md
  title: ESO 2.15.0 fake testing provider
- id: lifecycle
  resource: https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md
  title: ESO 2.15.0 lifecycle policies
- id: secret-consumption
  resource: https://kubernetes.io/docs/concepts/configuration/secret/
  title: Kubernetes Secret volume and environment consumption
- id: kind-release
  resource: https://github.com/kubernetes-sigs/kind/releases/tag/v0.33.0
  title: kind 0.33.0 node images
- id: helm-render
  resource: https://helm.sh/docs/helm/helm_template/
  title: Local Helm chart rendering
---

# Observe synthetic secret delivery and rotation

This lab separates five observations: controller readiness, the Kubernetes Secret, mounted content, a container's startup values, and application acceptance. You will run real ESO reconciliation against a fake source in a new disposable kind cluster. The fake provider returns static test values; it does not contact a cloud store.[^fake-provider]

From the repository root, an optional rendering check is:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/validate-lab.py --render-only
```

What it does: verifies the pinned chart checksum, renders the v1 CRDs and controller manifests using Helm 3.19.1, pins the controller images and removes temporary files. It requires Python, PyYAML, Helm and network access to the release asset, but does not access a cluster. Successful rendering is not API-server or controller execution.[^helm-render]

## Prepare the full environment

Use disposable Linux amd64 with Docker available, Python 3.13 and the checksum-pinned tools in the [version file](../../../../examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/lab-versions.json). The supplied installer supports that platform:

```bash
python -m pip install PyYAML==6.0.3
tools_dir=$(mktemp -d)
python examples/kubernetes/applications-and-tools/manifest-validation/install-tools.py --directory "$tools_dir" --versions examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/lab-versions.json
export PATH="$tools_dir:$PATH"
```

What it does: installs the YAML parser and verifies release checksums before placing kind 0.33.0, kubectl 1.37.0 and Helm 3.19.1 into an empty tools directory. The cluster uses the release's digest-pinned Kubernetes 1.37.0 node image. Keep the tool directory separate from shared installations.[^kind-release]

The full runner creates and deletes local containers. It always passes its private kubeconfig and context to kubectl, refuses a pre-existing generated cluster name, and never uses an external-store credential. Run it on a machine where that disposable workload is appropriate:

```bash
python examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/validate-lab.py --report secret-delivery-report.json
```

What it does: downloads the checksum-pinned ESO 2.15.0 chart, applies its CRDs and controller into the isolated cluster, and exercises the synthetic fixtures. It uses server-side apply for the large CRDs. The application Pod has no mounted service-account token, runs without root privileges, and reads only synthetic values.

## Follow the state transitions

The starting [ExternalSecret](../../../../examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/external-secret.yaml) uses Periodic refresh, Owner creation and Retain deletion policies. The target feeds one regular Secret mount, one `subPath` file and one environment variable.

| Stage | What a successful run requires |
| --- | --- |
| Initial delivery | Ready ESO objects, an owned target, and application acceptance of the original synthetic value. |
| Source update | The same Secret UID receives the changed value; the regular mounted file eventually changes. |
| Application observation | New value accepted and old value rejected by the demo; environment and `subPath` remain stale with unchanged Pod/container identity. |
| Intentional restart | A new Pod captures the current environment and `subPath` value. |
| Missing provider key | ExternalSecret not Ready while the retained last target and consumer remain usable. |
| Reference recovery | Restoring the key reference returns the ExternalSecret to Ready. |
| Refresh policy comparison | Periodic observes another change; OnChange/CreatedOnce hold during a bounded observation. An annotation triggers OnChange; deleting the Owner target exercises CreatedOnce recreation. |
| Controller outage | After controller Pods are absent, existing target/application state remains while a new target cannot be delivered; restarting the controller delivers the latest value. |
| Target lifecycle | Deleting the Owner ExternalSecret garbage-collects its target despite Retain; deleting an Orphan ExternalSecret preserves its target. |
| Cleanup | Both dedicated namespaces, the generated cluster and private files are removed. |

Normal Secret mounts update eventually; environment and `subPath` consumption have different update behavior. Application reload is an additional step.[^secret-consumption] Refresh policy, creation ownership and source-side deletion policy are independent controls.[^lifecycle]

The demo HTTP service rereads its current mounted file and compares a supplied synthetic value. That is a local acceptance demonstration, not authentication to a database or proof that a real credential authority revoked an old password. The script prints checks and version metadata rather than secret values.

## Read failures at the correct layer

A readiness timeout is a failed assertion. Distinguish tool/chart download errors, controller installation, API reconciliation, mount propagation and application acceptance. Do not replace a failed behavior check with a longer arbitrary sleep or count a rendering-only result as a cluster pass.

The OnChange/CreatedOnce negative observations are deliberately bounded and occur while Periodic reconciliation proves the controller is active. The controller outage starts only after its Pods are deleted; a scale request alone is not the outage precondition.

## Cleanup and limits

The runner deletes only its generated cluster and dedicated namespaces. Its temporary chart/manifests/kubeconfig are removed automatically. The optional JSON report and the separately allocated tools directory remain. Remove that exact tools directory after confirming its resolved path, or let the disposable environment remove it.

The [active workflow](../../../../.github/workflows/secret-delivery-lab.yml) runs the same exercise on Linux. No shared cluster, driver installation or cloud resources are part of cleanup. CSI rotation and provider authorization need their own environments and are not represented by this fake source.

## Evidence and limits

Sources and release metadata reviewed on 2026-12-14. The local Windows rendering check passed with Python 3.13.17 and Helm 3.19.1; Docker/kind execution is unavailable on that host. The baseline pins ESO/chart 2.15.0, kind 0.33.0, Kubernetes/kubectl 1.37.0 and digest-pinned controller, node and Python images.

The [hosted run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/49244958661) passed all nineteen checks at source revision `4938bc3290725203547e0de32cff9da32de908a6`. The [runtime report](../../../../examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/runtime-evidence.json) records Python/consumer 3.13.18, PyYAML 6.0.3, Docker 28.0.4 and the pinned controller/tool versions. It confirms unchanged Pod/container identity during file refresh, an intentional restart for startup values, controller Pod-deletion outage/recovery, target lifecycle and cleanup. The OnChange/CreatedOnce hold checks are bounded observations, not proof about every future reconcile. Real external-store identities, JSON-property extraction, network-provider failure, credential revocation and CSI behavior remain unexecuted. The page remains draft with no assigned human reviewer.

## Related links

- [Runnable files](../../../../examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/README.md)
- [Secret-management patterns](secret-management.md)
- [External Secrets Operator](external-secrets-operator.md)
- [Secrets Store CSI Driver](secrets-store-csi-driver.md)
- [Back to parent index](index.md)
- [Back to major area](../../index.md)
- [Back to root index](../../../../README.md)

[^fake-provider]: [ESO 2.15.0 fake testing provider](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/provider/fake.md).
[^lifecycle]: [ESO 2.15.0 lifecycle policies](https://github.com/external-secrets/external-secrets/blob/v2.15.0/docs/guides/ownership-deletion-policy.md).
[^secret-consumption]: [Kubernetes Secret volume and environment consumption](https://kubernetes.io/docs/concepts/configuration/secret/).
[^kind-release]: [kind 0.33.0 node images](https://github.com/kubernetes-sigs/kind/releases/tag/v0.33.0).
[^helm-render]: [Local Helm chart rendering](https://helm.sh/docs/helm/helm_template/).
