# Repository context

## Expanded topic routes

The [new learning paths](knowledge/index.md#expanded-learning-paths) use the existing OKF bundle and generated catalog. Keep source/API review distinct from runtime evidence; see the [audit](governance/archive/knowledge-base-audit.md). Preserve newer local learning and Terraform material while improving related topics.

The [section quality ledger](governance/section-quality-progress.md) records reviewed sections, remaining evidence, and the next focused batches. Read it before selecting ongoing improvement work.

## Beginner route maintenance

Start at [Start here](knowledge/start-here.md) and [local preflight](knowledge/cross-topic-guides/local-learning-preflight.md). The local learning workflow checks Git file recovery, Terraform state behavior, and a disposable kind deployment/failure/recovery path. Keep hosted execution, local platform setup, and independent reader evidence distinct; never infer cluster or cloud authority from a link check.

## Manifest-validation routing

Use [manifest validation](knowledge/kubernetes/applications-and-tools/manifest-validation/index.md) to separate text/semantic differences, versioned schema and Rego coverage, prospective API comparison and actual Service behavior. Its private-cluster runner uses synthetic fixtures and explicit contexts; hosted results are revision-specific. Helm/Helm Diff and GitOps selection guidance is not evidence that those integrations ran.

## Istio policy routing

The [Istio lab](knowledge/kubernetes/applications-and-tools/istio/security-lab.md) runs one sidecar request path through baseline connectivity, STRICT peer authentication, JWT validation and combined authorization. Use its recorded result for that pinned setup and the ambient guide for waypoint policy placement.

## kro composition routing

Use the [kro lab](knowledge/kubernetes/applications-and-tools/kro/application-lab.md) for a local generated API, aggregated controller permissions, workload readiness during updates, Service recreation, failure/recovery and deletion through the parent instance. Its files live under examples and its source references target kro 0.9.4.

## Collector runtime routing

Use the [Collector lab](knowledge/kubernetes/observability/collector-lab.md) to distinguish OTLP receiver acceptance, downstream debug evidence, bounded backend retries and gateway outage/recovery. Its runner creates an isolated kind cluster, requires backend Pod deletion before outage sends, verifies replacement identities and checks cleanup. EndpointSlice API state alone is not a traffic cutoff; debug output is not durable trace storage.

## Kafka aggregation runtime routing

Use the [aggregation tutorial](knowledge/cross-topic-guides/kubernetes-data-aggregation.md) for a one-partition Kafka/SQLite example, exact duplicate/late-event expectations and the crash gap between state and offset commits. Offline contracts and disposable-cluster runtime evidence have separate scopes; the single-node PVCs provide no replica or node-loss protection.

## Secret-delivery routing

Use [platform secret management](knowledge/kubernetes/applications-and-tools/platform-tooling/secret-management.md) to separate source storage, retrieval identity, delivery and application adoption. The [synthetic ESO lab](knowledge/kubernetes/applications-and-tools/platform-tooling/secret-delivery-lab.md) records nineteen passing Linux cluster checks for refresh/reload, policy triggers, missing-key and controller-outage recovery, ownership and cleanup; retain the exact source-revision evidence boundary. Fake-provider results cannot establish real-store authorization, revocation or CSI behavior. CSI release-specific flags are checked against the 1.6.2 source.

## Certificate lifecycle routing

Use [cert-manager](knowledge/kubernetes/applications-and-tools/platform-tooling/cert-manager.md) and [renewal/recovery](knowledge/kubernetes/applications-and-tools/platform-tooling/certificate-renewal-and-recovery.md) to distinguish issuance, private-key rotation, trust distribution and the certificate actually served. The example is schema-checked against cert-manager 1.22.0 and cmctl 2.7.0 help was checked; no controller, renewal, TLS, revocation or cleanup drill is implied. A Ready condition alone does not identify a particular completed renewal; inspect revision and consumer evidence too.

## GitOps encryption and Vault routing

Use the [local encryption lab](knowledge/kubernetes/applications-and-tools/platform-tooling/gitops-encryption-lab.md) for actual SOPS/kubeseal file cryptography, wrong/missing identities, integrity, recipient/data-key changes, sealing scopes and backup recovery. The 21-check Windows result uses synthetic values and fresh private keys; hosted Linux/Windows results are revision-specific. It does not execute Flux, KMS, a controller restore or credential revocation. The [Vault guide](knowledge/kubernetes/applications-and-tools/platform-tooling/vault.md) separates login identity, TokenReview authority, policies, delivery integrations and leases; its server procedures remain source-reviewed only.

## CDK contract routing

Use the [paired CDK lab](knowledge/cloud/aws/cdk/typescript-and-python-labs.md) for local synthesis and template regression checks. Its driver compares complete resource maps and submits sixteen weakened fixtures to both language contracts. Exact TLS statement matching guards principal/resource scope and added narrowing conditions. Keep template evidence separate from executed AWS authorization, deployment and retained-resource cleanup. The [construct identity guide](knowledge/cloud/aws/cdk/apps-stacks-and-constructs.md) adds a local rename/move/Default-wrapper demonstration. Use the deployment guide to distinguish local synthesis, AWS-backed diff methods and preview refactoring.

## AWS identity routing

Use [governance and human access](knowledge/cloud/aws/governance-and-access/index.md) for organization/account ownership, workforce federation, guardrails and offboarding. Use [AWS security](knowledge/cloud/aws/security/index.md) for request evaluation, credential behavior, workload identity and data/security operations. The access-review lab is a synthetic inventory join, never an IAM evaluator or session-containment attestation.

## Purpose

`engineering-knowledge-base` is a public, Git-backed collection of practical
engineering knowledge. Its canonical curated corpus is the
[Open Knowledge Format v0.2 bundle](knowledge/index.md), designed for human
reading and AI-agent retrieval.

## Repository boundaries

| Area | Role |
| --- | --- |
| [`knowledge/`](knowledge/index.md) | Canonical, CC BY 4.0 licensed knowledge bundle, Markdown only. Reader-facing concepts, news briefs, indexes, glossary, templates, and decisions live here. |
| [`examples/`](examples/README.md) | Runnable lab files that knowledge pages link to, in text formats only. |
| [`governance/`](governance/README.md) | Content and security policy, link allowlists, moderation lists, editorial policy, review ledgers, and archived plans. |
| Root files | Repository entry point, roadmap, licensing, and contributor instructions. |
| [`sources/`](sources/README.md) | Raw or archived input, not curated OKF knowledge. |
| [`knowledge-base-upgrade/`](knowledge-base-upgrade/README.md) | Develop-branch upgrade work and maintainer tooling. |
| [Website upgrade plan](knowledge-base-upgrade/features/knowledge-website/README.md) | Source-side contract and rollout plan for a separate static reading site. |
| [`.github/`](.github/PULL_REQUEST_TEMPLATE.md) and [`scripts/`](scripts/validate-okf.py) | Automation and validation, licensed under MIT. |

## Navigation model

1. Readers begin at [README.md](README.md), then open [knowledge/index.md](knowledge/index.md).
2. Each `index.md` lists its concepts and child indexes.
3. Concepts use related links to move across subjects and return to nearby indexes.
4. Agents read indexes first, then load only the concepts needed for a request.

## OKF profile

Every non-reserved Markdown file under `knowledge/` has parseable YAML
frontmatter. The repository requires `type`, `title`, `description`, `tags`,
`status`, `audience`, and `maintainer`.

`status` is `draft`, `stable`, or `deprecated`. The former `maturity` field
duplicated `status` and was retired on 2026-11-19. News briefs also require
`published`, `sources`, and `stale_after`, and may carry `alert: critical` with an
optional `alert_until`. Provenance, human review, generation details, and freshness are
optional and must be recorded only when evidence exists.

Use the official [OKF v0.2 specification](https://github.com/GoogleCloudPlatform/open-knowledge-format/blob/main/SPEC.md). The previous `knowledge-catalog` copy is frozen.

## Validation

- [`scripts/validate-okf.py`](scripts/validate-okf.py) enforces the repository's strict OKF producer profile.
- [`scripts/build-knowledge-catalog.py`](scripts/build-knowledge-catalog.py) derives a deterministic catalog for AI retrieval and maintenance tooling.
- [`scripts/validate-command-paths.py`](scripts/validate-command-paths.py) rejects fenced examples that still reference pre-OKF root paths.
- [`scripts/validate-retrieval-cases.py`](scripts/validate-retrieval-cases.py) keeps golden retrieval tasks aligned with real concepts and source IDs.
- [`scripts/evaluate-retrieval.py`](scripts/evaluate-retrieval.py) scores the [RAG lab](knowledge/llm/rag/repository-lab.md) against those tasks and unanswerable questions, and fails below agreed floors.
- [`scripts/kb-mcp-server.py`](scripts/kb-mcp-server.py) serves read-only search and fetch to AI hosts over MCP.
- [`scripts/report-knowledge-health.py`](scripts/report-knowledge-health.py) reports concept counts, trust, sourcing, and thin pages by area.
- [`scripts/check-github-labels.py`](scripts/check-github-labels.py) compares declared labels with GitHub; when `gh` is absent it uses the read-only REST API. Its tests cover pagination and failure reporting without credentials.
- [`scripts/validate-local-links.mjs`](scripts/validate-local-links.mjs) enforces valid internal links and reachability, a stricter rule than OKF consumer conformance.
- [`scripts/validate-repository-policy.py`](scripts/validate-repository-policy.py) enforces the [content policy](governance/content-policy.md): allowed text file types, no binaries or executables, safe Markdown, and safe, allowlisted links.
- [`scripts/fetch-untrusted-tree.py`](scripts/fetch-untrusted-tree.py) writes a pull request's files out as plain data for the trusted scan, without checking them out. The checker parses Markdown through [`scripts/markdown-nodes.mjs`](scripts/markdown-nodes.mjs); its packages are pinned in [`scripts/requirements-policy.txt`](scripts/requirements-policy.txt) and [`scripts/package-lock.json`](scripts/package-lock.json).
- [`scripts/moderate-content.py`](scripts/moderate-content.py) blocks profanity, explicit sexual language, and slurs using hashed term lists.
- The [repository gate](.github/workflows/repository-gate.yml) runs all checks, a secret scan, external link checks, and Markdown lint on every pull request and on `develop` and `main`. The [trusted content scan](.github/workflows/trusted-content-scan.yml) re-runs the policy and moderation checks from the default branch and records moderation cases.

## Validation scripts

The maintained scripts live in [`scripts/`](scripts/validate-okf.py). Use the
commands in [AGENTS.md](AGENTS.md) before committing.

## Licensing

Original prose and visual material in `knowledge/` are
[CC BY 4.0](LICENSES/README.md). Scripts, manifests, configuration, workflow
files, executable examples, and automation are [MIT licensed](LICENSE).
External citations are evidence, not permission to reproduce external material.
