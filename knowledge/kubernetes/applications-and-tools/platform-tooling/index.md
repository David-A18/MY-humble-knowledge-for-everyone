# Kubernetes platform tooling

A practical catalog of commonly encountered tools, organized by responsibility. This is a selection guide, not a measured popularity ranking. Each controller adds permissions, upgrades, and failure modes.

## Learning path

Read in order, or choose a task from the table.

| Guide | Use it for |
| --- | --- |
| [Choose Kubernetes platform tools](tool-selection.md) | Map operational needs to components and ownership. |
| [Helm and Kustomize](helm-and-kustomize.md) | Package applications and render environment overlays. |
| [Secret-management patterns](secret-management.md) | Choose a store, delivery mechanism, and rotation contract. |
| [External Secrets Operator](external-secrets-operator.md) | Review refresh policies, source-read failures and target ownership. |
| [Synthetic delivery lab](secret-delivery-lab.md) | Exercise ESO refresh, application reload, controller recovery and cleanup. |
| [Secrets Store CSI Driver](secrets-store-csi-driver.md) | Separate CSI files, optional Secret synchronization and reload. |
| [Vault on Kubernetes](vault.md) | Trace reviewer identity, policies, delivery choices and lease responsibilities. |
| [SOPS and Sealed Secrets](gitops-secrets.md) | Choose decryption boundaries, recipient changes and sealing scopes. |
| [Local encryption and recovery lab](gitops-encryption-lab.md) | Test actual SOPS/kubeseal identity failures, integrity, scope and recovery without a cluster. |
| [cert-manager](cert-manager.md) | Separate issuance, rotation, trust distribution and consumer reload. |
| [Certificate renewal and recovery](certificate-renewal-and-recovery.md) | Trace requests and verify a new issuance instead of relying on an old Ready condition. |
| [Storage and snapshots](storage-and-snapshots.md) | Choose CSI drivers, persistent storage, and recovery mechanisms. |
| [DNS and gateways](dns-and-gateways.md) | Separate DNS records, ingress routing, and service meshes. |
| [Policy, security, and scaling](policy-security-and-scaling.md) | Choose admission, scanning, runtime detection, and scaling tools. |

## Related links

- [Back to parent index](../index.md)
- [Back to root index](../../../../README.md)
