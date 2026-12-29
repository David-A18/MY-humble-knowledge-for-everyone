# Knowledge bundle log

## 2026-12-28

- Expanded cert-manager fundamentals and added a focused renewal/recovery route; recorded schema and CLI-help checks separately from unexecuted controller/TLS acceptance work.

## 2026-12-25

- Added a community AI projects section with seventeen pages on open projects, their authors, licences, use, opinions and limits, plus a credits page, and a Recommendations section with two pages on working with Claude Code.

## 2026-12-17

- Expanded Vault and GitOps encryption guidance, and added a local 21-check SOPS/kubeseal key, integrity, scope and recovery exercise with synthetic private files and explicit execution limits.

## 2026-12-14

- Expanded secret-delivery, ESO and CSI guidance and recorded nineteen synthetic ESO rotation/recovery/ownership and cleanup checks on a pinned private Linux cluster; real-provider and CSI evidence remain separate.

## 2026-12-13

- Expanded the remaining CDK guides with source-reviewed deployment boundaries, identity/refactoring explanations and a local five-variant identity example.

- Expanded the paired CDK lab with exact TLS policy checks, sixteen mutations per language, positive controls, malformed-input handling and an active synthesis-only workflow.

## 2026-12-12

- Added repository search and recurring merge-conflict guides, plus CI and patch validation examples.

- Added the Claude Code workflow recovery brief and expanded the platform and developer tooling guides with official references.

## 2026-12-11

- Replaced the Collector lab's Service-selector outage with verified backend Pod deletion and replacement, preserving retry/drop and recovery assertions.

- Expanded the Kafka aggregation tutorial with exact state/offset expectations, broker and consumer recovery, forced crash/replay, and disposable-cluster cleanup.

## 2026-11-30

- Expanded the Collector lab with downstream span checks, bounded retries, failure recovery and isolated cleanup. Runtime results are revision-specific in the linked workflow.

## 2026-11-26

- Expanded News coverage to explicitly include AI tools, agent skills, and open-source repositories. Added the Ruby MCP SDK Skills brief.

- Added the November Kubernetes patch release brief to the current weekly roundup.

## 2026-11-25

- Added a Route 53 hybrid DNS troubleshooting guide for inbound and outbound query paths.

- Added Terraform state lock recovery guidance and a locally executed two-client HTTP backend rehearsal.

- Added two platform news briefs, surfaced the weekly roundup on the knowledge home, and added a staging checklist for Kubernetes minor upgrades.

## 2026-11-23

- Reworked the kro lab with repository-root commands, versioned source links, aggregated controller permissions and readiness during updates. Added a disposable runtime runner for composition, recovery and deletion.

## 2026-11-19

- Added starter pages for Git practices and tricks and AWS fundamentals, storage, and troubleshooting; moved Kubernetes practices and tricks out of their indexes; removed the empty AWS solutions-architect and Azure sections; split three more long pages.
- Published the first news roundup (week of 16 November 2026): four briefs on AI models, a critical Java vulnerability, US interest rates, and the EU AI Act timeline.
- Split six oversized pages by reader task, expanded the four cross-topic outline pages into complete guides, and rewrote the beginner openings in plain language.
- Made the bundle Markdown-only: runnable lab files moved to the top-level `examples/` folder, and lab tutorials moved up to their topic indexes.
- Moved the sample OKF bundle out of the reader corpus, retired the duplicate `maturity` field, and removed the empty `ai-agents`, `ml`, `mlops`, and `assets` sections.
- Renamed ADR-0001 and ADR-0002 to lowercase kebab-case.
- Added the news section, the `News Brief` type, ADR-0006, and a news brief template.

## 2026-11-16

- Added a pinned, disposable Istio sidecar lab that stages peer authentication, JWT validation and authorization, with request and cleanup assertions.

## 2026-11-10

- Reviewed all five manifest-validation concepts and supporting indexes. Added real source-tool and private-cluster runners, immutable schema/tool inputs, explicit diff error handling, Service regression/recovery and Chainsaw negative coverage; keep hosted execution evidence distinct from local checks.

- Expanded AWS governance and human access with eleven concepts and a synthetic inventory-reconciliation lab. Linked existing security/workload/cluster identity routes, added account/access decision criteria, and kept local assignment calculations separate from effective IAM permissions and issued-session containment.

- Reviewed the beginner Git → local Kubernetes → Terraform route. Added environment preflight, pinned node/workload inputs, a strategic image patch, explicit kubeconfig targeting, separate Service/port-forward HTTP checks, and repeatable Git/Terraform/kind validation. Runtime results must be read for the exact tested revision.

- Expanded AWS security into a learning and operational path with nine new concepts and a local policy-contract lab. Rechecked existing OIDC/IRSA guidance and preserved the EKS comparison/lab routes. Local mutation tests are distinct from AWS policy evaluation and live authorization.

## 2026-11-02

- **RAG engine**: The lab now reports OKF trust and freshness on every hit, flags weak evidence, and covers `start-here.md` and decision records. Navigation pages and the synthetic OKF example left the index.
- **Retrieval evidence**: Golden cases and unanswerable questions are scored in CI. A read-only MCP server exposes search and fetch to AI hosts.
- **OKF guide**: Corrected the outdated statement about this repository's bundle status.

## 2026-10-29

- **FinOps quality pass**: Added eleven concepts for budget/forecast/anomaly workflows, reporting/unit economics, rightsizing/rate evidence, Kubernetes allocation, four AWS implementation routes, and synthetic calculation practice; expanded existing allocation/tagging guides.
- **Calculation evidence**: Thirteen local tests cover credits, exact-cent reconciliation, invalid data, zero units, quantity/rate overlap, normalized comparisons, and report side effects. Billing queries, notifications, purchases, production optimization, and realized savings are not claimed.
- **FinOps CI**: Added Python 3.13 execution of the synthetic tests/report with no credentials or account access.

- **Terraform quality pass**: Added twelve focused concepts for language, modules, providers/locks, workspace isolation, backends, review/CI, troubleshooting, and two local labs. Updated every Terraform index and retained the existing workflow/state learning route.
- **Executed Terraform evidence**: Terraform 1.17.1 local runs cover contracts and expected failures, plan statuses, stable keys, preserved IDs after moved blocks, workspace state separation, provider alias wiring, and cleanup; rechecked the original state lifecycle. Remote/cloud behavior remains explicit follow-up work.
- **Terraform CI**: Pinned the CLI teaching baseline and added both local lab runners to the existing Terraform workflow.

- **AWS networking quality pass**: Added VPC/subnet, effective-route, egress/NAT, endpoint/private-DNS, connectivity selection, diagnostics, and read-only inspection guides; expanded security groups, stateful controls, and CloudFront with official sources and practical verification boundaries.
- **Current AWS behavior**: Distinguished regional/zonal NAT, gateway/interface endpoints, modeled reachability/live traffic, and CloudFront cache isolation. Recorded CLI output-skeleton limits without claiming cloud execution.

- **Kubernetes troubleshooting quality pass**: Expanded four guides and added seven focused diagnostic routes with official sources, EndpointSlice checks, expected observations, safe recovery, and explicit unexecuted runtime boundaries.
- **Ongoing quality tracking**: Added the complete indexed-section progress snapshot, reconciled broad roadmap tasks with existing coverage, and added source-backed retrieval cases for the new diagnostic routes.
- **RAG no-evidence example**: Generate the test query at runtime so a literal nonsense string cannot match the tutorial that documents it.

- **Topic expansion**: Added ten requested learning routes, official source records/citations, and executable teaching examples in the current OKF layout.
- **Retrieval quality**: The RAG baseline retains repository citation paths and lifecycle labels and filters deprecated concepts.
- **Evidence boundary**: Local/schema tests and pending live infrastructure checks are distinguished in the publication audit.

## 2026-09-26

- **Publishing decision**: ADR-0005 accepts a separate static reading site built from pinned `main` revisions and moves reader testing to after the first release. The Markdown bundle remains canonical.

## 2026-09-21

- **Terraform workflow quality pass**: Expanded the stable core workflow guide with official Terraform CLI command sources, expected results, saved-plan handling, provider lock-file guidance, CI validation boundaries, and stop signals.
- **Terraform state quality pass**: Expanded the stable state-management guide with official Terraform state, backend, locking, remote-state, sensitive-data, plan, and state-command sources; added safer mental models, command guidance, drift handling, and recovery decision points.
- **Git troubleshooting quality pass**: Expanded the stable undo-and-recovery guide with official Git source records, safer decision paths, expected results, recovery limits, untracked cleanup guidance, reflog branch recovery, and disposable-repository validation evidence.

## 2026-09-20

- **Quality refactor**: Added a deterministic concept catalog, retrieval-case data, command-path validation, stronger metadata checks, and CI coverage for each.
- **Learning routes**: Extracted Kubernetes fundamentals and the Terraform local-state tutorial from reserved indexes into metadata-bearing concepts.
- **Foundation coverage**: Added safer `kubectl` inspection, Terraform fundamentals, and FinOps cost-allocation guides with official sources and review deadlines.
- **Migration repair**: Corrected post-migration command paths, Terraform formatting scope, and contributor index guidance.
- **Migration**: Moved the curated engineering knowledge corpus into this Open Knowledge Format v0.2 bundle.
- **Structure**: Replaced directory `README.md` indexes with reserved `index.md` files and added profile metadata to every concept.
- **Licensing**: Adopted CC BY 4.0 for authored knowledge and visual assets; repository code and automation remain MIT-licensed.
