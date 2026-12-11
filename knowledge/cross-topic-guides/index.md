# Cross-topic guides

Guides that connect multiple engineering areas into practical workflows.

## Beginner local route

Read [Start here](../start-here.md), check [local environment preflight](local-learning-preflight.md), and complete the [Kubernetes deployment/failure/recovery exercise](local-deployment-learning-path.md). After cluster cleanup, continue with [Terraform local state](../terraform/local-state-lifecycle.md). Git files, Kubernetes desired state, and Terraform state are separate learning boundaries.

## Added learning guides

- [IRSA S3 access on EKS: positive and negative tests](irsa-s3-access-on-eks.md) - Focused learning material and supporting examples.
- [Kafka data aggregation on Kubernetes](kubernetes-data-aggregation.md) - Count event-time windows and verify persistent restart, crash replay and recovery.
- [Cross-topic runnable examples](../../examples/cross-topic-guides/README.md) - Focused learning material and supporting examples.

## Quick paths

| Topic | Start here | Related foundations |
| --- | --- | --- |
| APISIX on EKS | [APISIX on EKS](apisix-on-eks.md) | [Apache APISIX](../kubernetes/applications-and-tools/apache-apisix.md), [APISIX architecture and deployment](../kubernetes/applications-and-tools/apisix-architecture-and-deployment.md), [APISIX security, traffic, and observability](../kubernetes/applications-and-tools/apisix-security-traffic-and-observability.md). |
| Flux or GitOps on EKS | [GitOps on EKS](gitops-on-eks.md) | [GitOps](../kubernetes/applications-and-tools/gitops.md), [Flux](../kubernetes/applications-and-tools/flux.md), [Flux reconciliation and Helm releases](../kubernetes/applications-and-tools/flux-reconciliation-and-helm.md). |
| Akamai, CloudFront, or CDN in front of EKS | [CDN in front of EKS](cdn-in-front-of-eks.md) | [Akamai vs. CloudFront](../cloud/edge/akamai-vs-cloudfront.md), [CDN caching and origin protection](../cloud/edge/cdn-caching-and-origin-protection.md), [Multi-CDN operations](../cloud/edge/multi-cdn-operations.md). |
| First local learning route | [Local deployment learning path](local-deployment-learning-path.md) | [Start here](../start-here.md), [Kubernetes fundamentals](../kubernetes/fundamentals/index.md), [Git undo and recovery](../git/troubleshooting/undo-and-recovery.md). |

| Guide | Coverage | Focus |
| --- | --- | --- |
| [Terraform on AWS](terraform-on-aws.md) | Outline | Use Terraform to manage AWS infrastructure safely. |
| [Local deployment learning path](local-deployment-learning-path.md) | Draft | Deploy, break, diagnose, recover, and clean up a local Kubernetes workload. |
| [Kubernetes on AWS](kubernetes-on-aws.md) | Developed | Operate Kubernetes workloads on AWS. |
| [GitHub Actions with Terraform](github-actions-with-terraform.md) | Outline | Validate and run Terraform from GitHub Actions. |
| [GitHub Actions with Kubernetes](github-actions-with-kubernetes.md) | Outline | Build CI/CD workflows for Kubernetes deployments. |
| [Deploying to EKS](deploying-to-eks.md) | Developed | Plan an EKS deployment workflow. |
| [EKS operations](eks-operations.md) | Developed | Combine AWS CLI and `kubectl` for day-to-day EKS operations. |
| [CDN in front of EKS](cdn-in-front-of-eks.md) | Developed | Put CloudFront, Akamai, or another CDN in front of EKS workloads. |
| [APISIX on EKS](apisix-on-eks.md) | Developed | Run Apache APISIX as an EKS API gateway. |
| [EKS to MSK applications](eks-to-msk-applications.md) | Developed | Connect EKS applications to Amazon MSK safely. |
| [Crossplane on AWS](crossplane-on-aws.md) | Developed | Run Crossplane in Kubernetes while managing AWS resources with bootstrap, identity, GitOps, and operations boundaries. |
| [GitOps on EKS](gitops-on-eks.md) | Developed | Operate EKS workloads with Argo CD or Flux. |
| [EKS workload identity](eks-workload-identity.md) | Developed | Choose between IRSA and EKS Pod Identity. |
| [EKS tooling cluster architecture](eks-tooling-cluster-architecture.md) | Developed | Design a dedicated EKS tooling cluster. |
| [Observability stack](observability-stack.md) | Outline | Outline observability components across cloud and Kubernetes. |
| [End-to-end deployment](end-to-end-deployment.md) | Outline | Connect source control, CI/CD, infrastructure, and runtime validation. |

[Back to root index](../../README.md)
