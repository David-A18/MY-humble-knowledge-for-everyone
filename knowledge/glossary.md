---
type: "Explanation"
title: "Glossary"
description: "Common terms used across the knowledge base."
tags: [glossary]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
- id: sops-key-management
  resource: https://getsops.io/docs/usage/key-management/
  title: SOPS key management
- id: sealed-scope
  resource: https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md
  title: Sealed Secrets 0.41.2 scopes and recovery
- id: vault-leases
  resource: https://developer.hashicorp.com/vault/docs/concepts/lease
  title: Vault leases
- id: certificate-api
  resource: https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go
  title: cert-manager Certificate API
---

# Glossary

Common terms used across the knowledge base.

| Term | Meaning |
| --- | --- |
| ADR | Architecture Decision Record; a short document that captures context, decision, and consequences. |
| AI | Artificial Intelligence; systems or workflows that perform tasks associated with reasoning, generation, prediction, or automation. |
| AI agent | An AI system that can follow goals, use tools, inspect context, and take multi-step actions with feedback. |
| Agent knowledge base | Curated corpus designed for agents and humans to search, fetch, cite, evaluate, and maintain with explicit provenance, trust, freshness, and review boundaries. |
| API gateway | A traffic entry point that routes API requests and often applies policy such as authentication, rate limits, TLS, and observability. |
| API product | Apigee bundle of API resources exposed to developers with access, quota, approval, and credential behavior. |
| Apigee | Google Cloud API management platform for API proxies, policies, products, developer apps, analytics, and hybrid API runtime patterns. |
| APISIX | Apache APISIX; an open-source API gateway that can run in Kubernetes and be configured through APISIX APIs, CRDs, or Gateway API integrations. |
| App registration | API management process where a client application is registered and receives credentials for approved API products. |
| Argo CD | Kubernetes GitOps controller that reconciles application desired state from Git or another source into target clusters. |
| Attested computation | OKF concept type that describes a sanctioned computation, its runtime, parameters, executor, receipt, and deterministic attester. |
| BackupRepository | Velero repository used by File System Backup or data movement to store volume data in object storage. |
| BackupStorageLocation | Velero custom resource that defines the object storage bucket, prefix, provider, and access mode used for backup artifacts. |
| Blue-green deployment | Release strategy that runs an old production-capable environment and a new production-capable environment at the same time, then moves traffic from the old version to the new version after validation. |
| Bootstrap | Frontend CSS and JavaScript toolkit for responsive layouts, reusable interface components, and utility classes. |
| Bootstrapping | Initial setup or startup work that prepares enough files, configuration, dependencies, services, or infrastructure for the next layer to run. |
| BSON | Binary JSON; MongoDB's binary document format for storing documents and typed values. |
| Canary deployment | Release strategy that sends a small percentage of production traffic to a new version first, then increases traffic gradually while monitoring health. |
| Capacity provider | Amazon ECS strategy that controls which infrastructure runs tasks and, for supported capacity types, how that capacity scales. |
| CDN | Content Delivery Network; an edge network that caches or accelerates content close to users. |
| CI | Continuous Integration; automated validation that runs on code changes. |
| CI/CD | Continuous Integration and Continuous Delivery or Deployment; in this repository, the lightweight process that validates documentation and lands content in `main`. |
| CD | Continuous Delivery or Continuous Deployment, depending on release process. |
| ClusterProviderConfig | Crossplane provider configuration that can be referenced across namespaces. |
| Claude Code | Anthropic coding agent that can use project memory, skills, commands, subagents, permissions, and MCP servers. |
| Codex | OpenAI coding agent that can use repository instructions, skills, plugins, MCP servers, and connected tools to inspect and change software projects. |
| Composition | Crossplane implementation that maps a composite resource to composed resources through a function pipeline. |
| Composition Function | Crossplane package that supplies logic used by a Composition or Operation. |
| Composition Revision | Crossplane-generated immutable version of a Composition used for rollout and rollback control. |
| Composed resource | Kubernetes resource created for one Crossplane composite resource by a Composition, often a provider managed resource. |
| Configuration Package | Crossplane OCI package that bundles platform APIs, compositions, and package dependencies. |
| Composite Resource | Crossplane resource instance created from a Composite Resource Definition. |
| Composite resource claim | Legacy Crossplane user-facing request object that creates or binds to a composite resource; namespaced XRs are the default mental model in Crossplane v2 designs. |
| Composite Resource Definition | Crossplane definition that creates a custom platform API schema. |
| CRD | CustomResourceDefinition; a Kubernetes object that defines a custom API resource. |
| Crossplane | Kubernetes-native control-plane framework for reconciling external infrastructure and custom platform APIs. |
| CSI snapshot | Kubernetes snapshot workflow for CSI-backed persistent volumes using VolumeSnapshot, VolumeSnapshotContent, and VolumeSnapshotClass resources. |
| CIDR | Classless Inter-Domain Routing; prefix notation for an IP address range, such as `10.40.0.0/16`. Start with [VPC address planning](cloud/aws/networking/vpc-and-subnet-fundamentals.md). |
| DeploymentRuntimeConfig | Crossplane package-runtime configuration for provider or function pods. |
| DevOps | Engineering practices that connect software delivery, automation, operations, and reliability work. |
| Deterministic extraction | Parsing exact machine-readable facts from authoritative producers with code rather than asking a model to recreate them. |
| EndpointSlice | Kubernetes resource publishing a group of Service backend addresses, ports, and conditions; inspect all matching slices during [Service troubleshooting](kubernetes/troubleshooting/service-connectivity.md). |
| ECR | Amazon Elastic Container Registry; AWS managed registry for container images and OCI-compatible artifacts, including Helm charts. |
| ECS | Amazon Elastic Container Service; AWS-native container orchestration for running, managing, and scaling containerized applications. |
| ECS service | Amazon ECS resource that keeps a desired number of task definition instances running and replaces failed or unhealthy tasks. |
| EKS | Amazon Elastic Kubernetes Service; AWS managed Kubernetes service for running Kubernetes clusters on AWS and supported hybrid environments. |
| ENI | Elastic Network Interface; a resource interface in an AWS subnet with addresses and security-group associations. |
| EnvironmentConfig | Crossplane composition data object that provides XR-specific in-memory environment values. |
| External name | Crossplane annotation that maps a Kubernetes managed resource to its real external resource identifier. |
| First-consumer binding | StorageClass mode delaying volume provisioning/binding until a consuming Pod enables compatible placement; see [storage diagnosis](kubernetes/troubleshooting/persistent-volume-failures.md). |
| Fargate | AWS serverless container compute option for running ECS tasks or EKS pods without managing servers. |
| Cost avoidance | Modeled cost that would have occurred under a stated counterfactual; distinct from a demonstrated invoice reduction. See [savings validation](finops/rightsizing-and-savings-validation.md). |
| Cost basis | The chosen accounting metric and charge scope, such as amortized versus cash-timed views; keep it consistent in [reports](finops/reporting-and-unit-economics.md). |
| FinOps | A cloud financial management discipline focused on cost visibility, accountability, and optimization. |
| File System Backup | Velero volume backup method where node-agent reads mounted pod volumes and stores file data in object storage. |
| FunctionRevision | Crossplane package revision object for a concrete installed function version. |
| GitOps | An operating model where Git stores desired state and controllers reconcile infrastructure or workloads from that state. |
| Helm | Kubernetes package manager that installs versioned charts as tracked releases. |
| IaC | Infrastructure as Code; managing infrastructure through versioned declarative or procedural definitions. |
| IRSA | IAM Roles for Service Accounts; an EKS pattern that uses Kubernetes service account tokens and IAM OIDC trust to provide AWS credentials. |
| JWKS | JSON Web Key Set; a document containing public keys used to verify tokens signed by an identity provider. |
| Kafka | Distributed event streaming platform used for durable event logs, producers, consumers, and stream processing. |
| K9s | Terminal UI for navigating, inspecting, and operating Kubernetes clusters through the Kubernetes API. |
| kind | Kubernetes in Docker; a local Kubernetes tool that runs cluster nodes as containers. |
| Knowledge bundle | A self-contained directory of Markdown knowledge documents, commonly used as the distribution unit for OKF. |
| Knowledge source of truth | Versioned derived knowledge corpus that agents and humans serve from and review, distinct from the upstream source-of-truth producer. |
| Kopia | Backup tool used by Velero File System Backup and data movement paths to store deduplicated volume data. |
| KRaft | Kafka's Raft-based metadata mode that replaces ZooKeeper for Kafka cluster metadata management. |
| Least privilege | Granting only the permissions needed to perform a task. |
| LLM | Large Language Model; a model trained to process and generate language and other structured content. |
| Machine-owned region | Documentation region generated from deterministic source data and protected from model-authored claims or manual drift. |
| Managed Resource | Crossplane provider-defined Kubernetes object that represents an external resource. |
| Managed Resource Activation Policy | Crossplane v2 policy that activates selected managed-resource APIs from a provider. |
| Managed Resource Definition | Crossplane v2 representation of a provider managed-resource API before or while it is activated into a Kubernetes CRD. |
| ML | Machine Learning; systems that learn patterns from data to make predictions, classifications, or decisions. |
| MCP | Model Context Protocol; a standard protocol for connecting AI hosts to external tools, resources, and prompt providers. |
| MCP client | The MCP connection inside an AI host that sends requests to MCP servers and receives their responses. |
| MCP host | The AI application or environment that the user interacts with, such as an agent app, IDE, or chat product. |
| MCP server | An integration process or service that exposes tools, resources, and prompts to an MCP host through an MCP client. |
| MLOps | Operational practices for deploying, monitoring, governing, and maintaining machine learning systems. |
| MongoDB | Document database that stores JSON-like BSON documents and supports flexible document modeling. |
| MSK | Amazon Managed Streaming for Apache Kafka; AWS managed service for Kafka-compatible streaming workloads. |
| MTTR | Mean Time To Recovery; a reliability metric for how quickly service is restored after failure. |
| MVP | Minimum Viable Product; the smallest useful product version that can deliver value to real users and support learning from real usage. |
| NACL | Network access control list; AWS subnet-boundary, ordered, stateless allow/deny rules. Check the [request and reply path](cloud/aws/networking/stateful-networking.md). |
| NAT gateway | AWS managed network address translation for workload-initiated flows; [zonal and regional modes](cloud/aws/networking/internet-and-nat-egress.md) have different placement behavior. |
| OIDC | OpenID Connect; identity protocol built on OAuth 2.0 that issues signed identity tokens with claims. |
| Node-agent | Velero DaemonSet that runs file-system backup and data movement work on Kubernetes nodes. |
| OKF | Open Knowledge Format; an open Markdown and YAML-frontmatter specification for portable human- and agent-readable knowledge bundles with structured metadata. |
| Operation | Crossplane run-to-completion function pipeline for maintenance or operational tasks. |
| Pilot | Controlled real-world rollout of a more complete solution to a limited audience before wider launch. |
| PKCE | Proof Key for Code Exchange; an OAuth 2.0 extension used with authorization code flows to reduce authorization-code interception risk. |
| Platform API | Stable internal API exposed by a platform team to hide implementation details behind a product-like request shape. |
| PoC | Proof of Concept; a small, time-boxed effort used to prove whether an idea, technology, integration, architecture, or approach is feasible. |
| PrivateLink | AWS private service/resource connectivity through supported endpoint types; [gateway endpoints use a different route-based mechanism](cloud/aws/networking/vpc-endpoints-and-private-dns.md). |
| Prompt | Reusable instruction template that guides a model or agent for a specific interaction or workflow. |
| Provenance | Metadata that records the sources a claim or knowledge document derives from. |
| Prototype | Early model used to explore shape, interaction, behavior, or design before a full implementation. |
| Provider | Crossplane OCI package that installs managed-resource APIs and controllers for an external system. |
| ProviderConfig | Crossplane provider configuration scoped to a namespace. |
| ProviderRevision | Crossplane package revision object for a concrete installed provider version. |
| RPO | Recovery Point Objective; acceptable data loss measured in time. |
| RAG | Retrieval-Augmented Generation; pattern where relevant source material is retrieved and provided to a model before it answers. |
| RDF | Resource Description Framework; W3C graph data model for representing information as triples, graphs, datasets, and identifiers. |
| RTO | Recovery Time Objective; acceptable time to restore service after an outage. |
| Runbook | A repeatable operational procedure for known tasks or incidents. |
| SHACL | Shapes Constraint Language; W3C language for validating RDF graphs against shapes. |
| Service Connect | Amazon ECS capability for service discovery, service-to-service connectivity, and traffic monitoring between ECS services. |
| Skill | Reusable AI workflow package, usually centered on `SKILL.md` plus optional references, scripts, and assets. |
| Semantic reranking | Retrieval step that reorders lexical or candidate results by semantic similarity when measured vocabulary mismatch justifies the extra cost. |
| SonarQube | Code quality and security analysis platform that uses scanners, quality profiles, quality gates, and pull request analysis to report code issues. |
| SLO | Service Level Objective; a reliability target for a service behavior. |
| Spike | Short investigation used to learn enough to estimate, design, or make a technical decision. |
| Tagging strategy | A consistent scheme for metadata used in ownership, cost allocation, automation, and governance. |
| Task definition | Amazon ECS versioned blueprint that describes container images, CPU, memory, networking, IAM roles, logging, secrets, and volumes for a task. |
| Task role | IAM role associated with an ECS task that grants application containers permission to call AWS APIs. |
| Provider alias | Named Terraform provider configuration passed explicitly to resources/modules; see [provider requirements and wiring](terraform/fundamentals/providers-and-dependency-locking.md). |
| State lock | Backend concurrency mechanism intended to prevent overlapping Terraform state writers; distinct from the [provider dependency lock file](terraform/fundamentals/remote-backends-and-locking.md). |
| Terraform CLI workspace | Separate state selection for one configuration/backend; it does not establish a separate credential or access-control boundary. See [workspace isolation](terraform/fundamentals/cli-workspaces-and-environment-isolation.md). |
| Unit economics | Relating a defined cost scope to comparable useful business output, with an explicit denominator and period. See [reporting guidance](finops/reporting-and-unit-economics.md). |
| Tool | A callable capability exposed to an AI model or agent so it can query data, perform computation, or take an action. |
| Tooling cluster | Kubernetes cluster dedicated to platform tools such as GitOps, observability, policy, CI/CD runners, or developer experience services. |
| Usage | Crossplane resource that protects a depended-on resource from deletion or controls deletion ordering. |
| Velero | Kubernetes backup, restore, disaster recovery, and cluster migration tool that stores cluster resources in object storage and can protect persistent volume data. |
| Vector store | Disposable search index that stores embeddings and metadata so retrieval can find semantically similar documents or chunks. |
| VolumeSnapshot | Kubernetes request for a point-in-time snapshot of a persistent volume claim. |
| VolumeSnapshotClass | Kubernetes object that defines snapshot behavior and CSI driver settings for VolumeSnapshot resources. |
| VolumeSnapshotLocation | Velero custom resource that defines provider-specific volume snapshot configuration. |
| XR | Composite Resource; an instance of an XRD-defined platform API. |
| XRD | Composite Resource Definition; the Crossplane object that defines a platform API schema. |
| Ambient mesh | Istio deployment model using ztunnel for secure L4 transport and optional waypoint proxies for L7 processing. |
| BM25 | Lexical relevance-ranking function used by search engines such as SQLite FTS5. |
| CDK | AWS Cloud Development Kit; constructs that synthesize CloudFormation infrastructure. Try the [paired synthesis lab](cloud/aws/cdk/typescript-and-python-labs.md) and [resource identity guide](cloud/aws/cdk/apps-stacks-and-constructs.md). |
| CEL | Common Expression Language; bounded expressions used by systems such as kro to connect resource inputs and outputs. |
| cert-manager | Kubernetes certificate issuance/renewal controllers; see [issuance, rotation and trust boundaries](kubernetes/applications-and-tools/platform-tooling/cert-manager.md).[^certificate-api] |
| Certificate revision | cert-manager status field identifying the currently issued certificate revision; use it with [renewal and consumer checks](kubernetes/applications-and-tools/platform-tooling/certificate-renewal-and-recovery.md).[^certificate-api] |
| Data aggregation | Combining records into summaries such as grouped counts, sums, or time-window results; try the [Kafka aggregation lab](cross-topic-guides/kubernetes-data-aggregation.md). |
| Dev Container | Portable development-environment configuration using the Dev Container specification. |
| Drift | Difference between actual state and the declared intended state. |
| eBPF | Technology for executing verified programs at supported hook points, commonly in the Linux kernel. |
| ESO | External Secrets Operator; reconciles external-store values into Kubernetes Secrets. See [refresh and ownership](kubernetes/applications-and-tools/platform-tooling/external-secrets-operator.md) and the [synthetic delivery lab](kubernetes/applications-and-tools/platform-tooling/secret-delivery-lab.md). |
| FTS5 | SQLite full-text-search extension supporting indexed lexical queries and BM25 ranking. |
| Gitpod | Cloud development-environment product lineage that evolved into Ona; distinguish Gitpod Classic configuration from current Ona workflows. |
| Istio | Service mesh providing workload identity, transport security, traffic policy, and telemetry. |
| kro | Kube Resource Orchestrator; composes resources into reusable Kubernetes APIs using ResourceGraphDefinitions. |
| mTLS | Mutual TLS; both connection peers authenticate using certificates while transport is encrypted. |
| o11y | Numeronym for observability: eleven letters between the initial o and final y. |
| Ona | Platform evolved from Gitpod for reproducible environments and software-engineering agent workflows; availability is version-sensitive. |
| OTLP | OpenTelemetry Protocol for transporting telemetry signals; try the [Collector delivery lab](kubernetes/observability/collector-lab.md). |
| Pixie | Kubernetes debugging/observability project using eBPF and other sources to collect supported telemetry. |
| Regression | Previously working behavior broken by a change; configuration comparison alone cannot rule it out. |
| Reranking | Reordering a retrieved candidate set using an additional relevance model or scoring step. |
| ResourceGraphDefinition | kro definition containing a generated API schema and resource graph. |
| readyWhen | kro expressions that decide when a graph resource is ready for dependent processing. The [composition lab](kubernetes/applications-and-tools/kro/application-lab.md) checks the current Deployment generation and replica health. |
| SOPS | Tool for encrypting selected configuration values; [recipient updates and data-key rotation](kubernetes/applications-and-tools/platform-tooling/gitops-secrets.md) are separate operations.[^sops-key-management] |
| Sealed Secrets | Encrypts Secret payloads for a controller's key and scope; try the [local scope/recovery exercise](kubernetes/applications-and-tools/platform-tooling/gitops-encryption-lab.md).[^sealed-scope] |
| Vault lease | Lifetime and renewal metadata for a generated credential; see [Vault lifecycle boundaries](kubernetes/applications-and-tools/platform-tooling/vault.md).[^vault-leases] |
| Watermark | Stream-processing estimate of event-time progress used to decide when a window is complete. |
| Waypoint | Istio ambient proxy providing supported L7 processing for enrolled traffic. |
| Explicit deny | An applicable policy denial that overrides permission grants for the request. |
| Implicit deny | Access is denied because the applicable authorization path lacks the required permission grant. |
| PassRole | IAM permission to delegate a specified role to an AWS service; distinct from assuming that role directly. |
| Session policy | Policy restricting permissions for a temporary AWS role session; does not independently grant permissions. |
| Envelope encryption | Encrypting data with a data key and protecting that data key under another key. |
| Kubeconfig context | Named cluster/user/namespace selection used by kubectl; explicit flags can keep a lab independent of the globally selected context. |
| Rollout | Controlled transition to a new workload Pod template; current availability and update progress are separate observations. |
| Surge capacity | Additional capacity needed while new Pods start before old replicas are removed during a rolling update. |
| Organizational unit (OU) | AWS Organizations hierarchy node grouping accounts under shared controls; distinct from a user group. |
| SCP | Service control policy: organization permission guardrail for applicable principals in member accounts; grants no permissions itself. |
| RCP | Resource control policy: organization guardrail on supported member-account resources, including access by external principals. |
| Permission set | Identity Center policy template provisioned as controlled roles in assigned AWS accounts. |
| Account access manager | IAM account-access model mapping Identity Center users/groups to existing IAM roles; distinct from permission sets. |
| SCIM | System for Cross-Domain Identity Management; provisions directory identities/groups separately from SAML sign-in. |
| Account vending | Owned workflow for requesting, creating, baselining and handing over governed accounts. |
| Break-glass access | Prepared exceptional access path with defined outage dependencies, controlled activation, evidence and return to normal operations. |

[Back to root index](../README.md)

## Manifest-validation terms

| Term | Meaning |
| --- | --- |
| Semantic manifest difference | A parsed object-field change, distinguished from whitespace or mapping-key order; see [rendered comparison](kubernetes/applications-and-tools/manifest-validation/rendered-yaml-comparison.md). |
| Configuration drift | Divergence between identified intended state and live state; see [live comparison](kubernetes/applications-and-tools/manifest-validation/live-drift.md). |
| Behavioral regression | Previously working behavior broken by a change; the [routing lab](kubernetes/applications-and-tools/manifest-validation/regression-lab-and-ci.md) tests actual Service traffic. |
| Schema coverage | Which rendered objects have matching versioned schemas and were actually validated; missing or skipped objects need explicit handling. |

[^sops-key-management]: [SOPS key management](https://getsops.io/docs/usage/key-management/).
[^sealed-scope]: [Sealed Secrets 0.41.2](https://github.com/bitnami/sealed-secrets/blob/v0.41.2/README.md).
[^vault-leases]: [Vault leases](https://developer.hashicorp.com/vault/docs/concepts/lease).
[^certificate-api]: [cert-manager 1.22.0 API](https://github.com/cert-manager/cert-manager/blob/v1.22.0/pkg/apis/certmanager/v1/types_certificate.go).
