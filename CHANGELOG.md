# Changelog

All notable changes to this repository are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this repository uses calendar-aware, human-readable release notes rather than package versioning.

## Unreleased

- Added a community project page on SkillSpector, NVIDIA's open-source scanner for agent skills.

- Added three news briefs dated 2 January on the US list of cryptography to replace, the Claude chat titles sent to Sift, and South Korean chip exports. Marked the December post-quantum brief as deprecated. Updated the Ansible Galaxy, SOGo and mailcow, Blackboard, and China AI law briefs with new facts.

- Added four news briefs dated 29 December on the Ansible Galaxy security incident, the mailcow mailbox flaw, the Nu Html Checker server flaw, and the draft AI law in China. Updated the PaperCut brief with the released fix and the Blackboard brief with the return of the service.

- Added three news briefs dated 27 December on NemesIIS attacks on Windows web servers, the Adminer login page flaw, and the New York RAISE Act. Updated the Blackboard brief with the restoration plan.

- Described in the news editorial policy how the scheduled tasks publish news and community project pages, and added nine official source sites approved by the maintainer.

- Corrected the source for the ACME staging advice on the cert-manager page.

- Corrected the brief on fake agent skills: the recovery steps now include reinstalling Windows and replacing crypto wallets, as the JFrog analysis advises.

- Expanded cert-manager guidance with versioned rotation defaults, trust/CA lifecycle boundaries and focused renewal/recovery checks; validated the example schema and cmctl help without claiming cluster execution.

- Added three news briefs dated 26 December on fake agent skills on skills.sh, the SMB signing flaw in Windows and Samba, and the MongoDB Ops Manager password reset flaw.

- Added three news briefs dated 26 December on malicious AdalFlow and PyMilvus releases, the Blackboard outage, and Proxmox VE console flaws.

- Added three news briefs dated 25 December on PaperCut attacks, the anacron backdoor, and the US chip export bill. Updated the OpenAI EIM-1 brief with details from the incident report.

- Added six news briefs dated 25 December on the HCP Terraform incident, exploited Apple and ServiceNow flaws, the Azure Storage outage, the OpenAI EIM-1 report, and US inflation.

- Added two AI sections: community projects, which explains and credits seventeen open projects and ideas made by other people, and Recommendations, which covers the Claude Code talk by its creator and what has changed since.

- Added Velero 1.19 plugin matching and Restic removal warnings, and Crossplane 2.5 upgrade checks.

- Added six December news briefs on exploited security flaws, post-quantum migration, new Claude, Gemini, and OpenAI models, and interest rates. Marked the November Federal Reserve brief as deprecated and listed the week of 14 December on the News page.

- Added a synthetic trace troubleshooting check to the observability stack guide.

- Updated the EKS Service troubleshooting example to inspect Service-specific EndpointSlices.

- Added Flux 2.10 object identity upgrade checks to the GitOps on EKS guide.

- Added CloudFront origin TLS troubleshooting to the CDN and EKS guide.

- Expanded Vault authentication/delivery/lease guidance and SOPS/Sealed Secrets recovery boundaries; added a local 21-check encryption lab with Windows evidence and Linux/Windows CI jobs.

- Added a December news brief on beta Tasks support in the MCP Ruby SDK.

- Added IAM consumer authorization checks to the EKS-to-MSK guide.

- Added a read-only EKS managed add-on health check.

- Added an EBS volume placement example to the stateful versus stateless guide.

- Added a Kubernetes 1.38 news brief with client and API compatibility checks.

- Corrected the stateless replica replacement commands and added a session continuity check.

- Added a worked RPO and RTO restore-drill example to the AWS stateful design checklist.

- Added Google Cloud Apigee API key fault diagnostics.

- Added guidance for verifying Akamai and CloudFront cache purges across query variants.

- Added a CloudFront minimum TTL example to the CDN and edge fundamentals guide.

- Added a shared-origin failure scenario and Route 53 DNS verification to the multi-CDN guide.

- Added pre-cutover and bake-period verification for ECS-managed blue-green deployments.

- Added retryable-write compatibility checks to the DocumentDB and MongoDB Atlas comparison.

- Added Amazon MSK bootstrap endpoint selection and connection troubleshooting.

- Added ECS target group health checks to the EKS-to-ECS migration guide.

- Added an application IAM migration example to the ECS and EKS comparison.

- Added Amazon ECS rolling deployment diagnostics and clarified rollback eligibility.

- Clarified which IAM role to inspect for ECR image pulls on EKS EC2 nodes and Fargate.

- Expanded MongoDB data-modeling guidance with an order example and official references.

- Clarified MongoDB shard targeting and how to read your own write from a secondary.

- Added source-backed MongoDB logical backup and restore verification guidance.

- Clarified MongoDB document identity, Extended JSON types, and single-document atomicity.

- Clarified Kafka partition selection and committed offsets with Apache Kafka references and a restart example.

- Added Kafka topic-design checks for partition expansion and replay retention.

- Added Kafka operations guidance for inspecting consumer positions and distinguishing replica health metrics.

- Documented snapshot consistency and the MCP adapter in the knowledge-base reference architecture.

- Added source-backed diagnostics for knowledge-base retrieval and reranking.

- Clarified knowledge-base retrieval and answer evaluation with official sources and a worked ranking example.

- Clarified the EU AI Act news brief using the enacted regulation.

- Corrected the K9s guide's Kubernetes authorization check for Pod logs.

- Added source-backed guidance on checking Argo CD and Flux resource ownership.

- Expanded Argo CD sync policy and Flux revision troubleshooting guidance.

- Expanded Gateway API migration, route status, and TLS troubleshooting guidance.

- Added a December news brief on the Codex Cloud plugin picker.

- Added a December news brief on Vercel Skills 1.11.0 sync behavior when the root package manifest is invalid.

- Clarified Helm client and server previews and how to hide Secret manifests.

- Added Kubernetes checks for StatefulSet storage retention and CRD version retirement.

- Added ripgrep and Git rerere guides and expanded the jq and Git patch checks.

- Added a Claude Code workflow recovery brief and expanded the MCP, Docker Compose, Git bisect, kind, Kubernetes rollout, and Terraform guides.

- Updated the December News briefs for Claude Code and Vercel Skills.

- Clarified Git history searches and kind image troubleshooting.

- Closed two ways past the link check by parsing Markdown with the same parser the website uses, extended it to frontmatter addresses, and added the already cited mkdocs.org and backstage.io to the domain allowlist.

- Changed the trusted content scan to fetch pull-request files as data, so contributions from forks can be scanned without checking them out.

- Added a Kubernetes PVC troubleshooting check for Pod templates that bypass scheduler placement.

- Added DNS policy troubleshooting for host-networked Kubernetes Pods.

- Added news workflow summaries for discovery mode, empty drafts, and pending review.

- Labeled scheduled news runs by their Spain morning or US Eastern midday slot.

- Added a news brief about Claude Code local review guidance in REVIEW.md.

- Expanded scheduled news release discovery to three pages per upstream project.

- Recorded scheduled news discovery evidence and documented how to check a missed run.

- Added a news brief about replica readiness checks in Docker Compose 5.8.1.

- Added a news brief on locked skill revisions in Vercel Skills CLI 1.9.1.

- Added a source verification procedure for scheduled technology news briefs.

- Corrected kubectl label filtering and documented diff exit codes and pruning previews.

- Clarified how to interpret missing and recent kubectl resource metrics.

- Clarified EndpointSlice readiness and terminating endpoints in Kubernetes Service troubleshooting.

- Documented how to pin rollout status to a specific Kubernetes Deployment revision.

- Added Kubernetes troubleshooting guidance for distinguishing node-pressure evictions from container restarts.

- Added a tested guide to inspecting, resolving, and aborting a conflicted Git merge.

- Added an official-source guide to diagnosing rejected Git pushes.

- Documented and tested recovery of a deleted local Git branch using the HEAD reflog.

- Added a tested guide to recovering commits from a detached Git HEAD.

- Documented how to identify deletions and replacements when reviewing saved Terraform plans.

### Added

- Expanded CDK fundamentals, construct identity and deployment diagnostics; added a local identity demonstration and clarified AWS-backed diff/refactor and retention limits.

- Expanded secret-delivery selection, ESO lifecycle and CSI guidance; added a checksum-pinned synthetic ESO cluster lab and Linux workflow with nineteen recorded runtime checks, distinct from rendering and real-provider authorization.

- Tightened paired CDK TLS-policy assertions and added template mutation controls, exact cross-language comparison and active CI; clarified encryption and retention evidence limits.

- Made Collector outage tests wait for backend Pod deletion, reject a running backend, and verify replacements; increased the bounded retry window for restart recovery.

- Added a reproducible Kafka aggregation crash/replay and broker-recovery lab with pinned images, persistent state and runtime CI.

- Added a Claude Code managed marketplace update brief.

- Added a source-reviewed S3 object-version recovery guide.

- Added an isolated Collector delivery, backend retry/expiry and gateway recovery lab with pinned images and CI. Corrected its repository-root command paths.

- Added a tested two-connection SQLite writer contention example.

- Added a tested SQLite query-plan comparison with a composite index.

- Added a verified SQLite foreign key enforcement example.

- Added a news brief on JWT authorizers for Amazon API Gateway REST APIs.

- Added a verified Terraform provider mocking example for output assertions.

- Added a Git range-diff guide with a verified rebase and patch-pairing example.

- Added an actionlint guide with a locally verified workflow syntax example.

- Added a Ruby MCP SDK 1.12.0 brief on caller-specific tool discovery and resource registration.

- Added a ShellCheck quoting and CI guide with locally verified diagnostics and exit statuses.

- Added a twice-daily, primary-source release discovery workflow that drafts reviewable News Briefs.

- Added an Agent Skills news brief and documented website discovery through the shared catalog.

- Added a comparison of jq and two yq implementations with executed JSON and YAML checks.

- Added a Docker Compose configuration guide with tested merge and interpolation examples.

- Added a Git bisect regression guide and recorded a local worktree rehearsal.

- Added a source-reviewed Stern guide with bounded snapshots, rollout streams, and troubleshooting.

- Added a news brief on the November Kubernetes patches for the 1.35, 1.36, and 1.37 series.

- Added a Route 53 hybrid DNS troubleshooting guide for AWS and on-premises query paths.

- Added a Terraform state lock recovery guide and a disposable HTTP backend rehearsal.

- Added a Kubernetes minor upgrade guide and two November news briefs, linked from the knowledge home.

- Added optional critical alerts for news briefs: `alert: critical` and `alert_until`, checked by the OKF validator, carried into the generated catalog when set, and described in the news editorial policy and the news brief template.

- Added a pinned kro composition runner and CI workflow for generated API validation, scaling, Service recreation, image failure/recovery and parent cleanup. Corrected the lab working directory, raw-install RBAC and workload readiness.

- Added a single required repository gate, a content and security policy, a repository policy checker (text-only file types, no binaries or executables, hidden-Unicode detection, safe Markdown, and allowlisted, safe links), a hashed-term moderation scanner, and a trusted content scan that pull requests cannot weaken and that records moderation cases for maintainers.

- Added gitleaks secret scanning, SHA-pinned GitHub Actions, and Dependabot updates for actions.

- Added a news section with ADR-0006, a news editorial policy, a news brief template, and validator rules for dated, sourced, expiring briefs.

- Added plain-language writing rules to the authoring instructions.

- Added starter pages for Git commits and pull requests, Git productivity tricks, AWS fundamentals, choosing S3, EBS, or EFS, and AWS troubleshooting first checks, and plain openings for the Git, AWS, and FinOps entry pages.

- Published the first weekly news roundup with four sourced briefs, and indexed news in the RAG lab with new retrieval cases.

- Expanded the GitHub Actions with Terraform, GitHub Actions with Kubernetes, Terraform on AWS, and end-to-end deployment outlines into complete guides.

- Added a reproducible Istio sidecar CI lab with baseline connectivity, STRICT mTLS, JWT validation and combined identity authorization checks.

- Reworked manifest validation into an executable source/API/behavior path: pinned tools and schemas, eight real offline checks, a private kind runner for live diff and Service recovery, and Chainsaw positive/negative tests. Added a Linux CI gate; hosted execution is revision-specific and Helm/GitOps integrations remain follow-ups.

- Replaced the AWS governance outline with ten focused guides and a synthetic access-review tutorial. Covered current Identity Center/account access manager choices, permission sets, OU/SCP/RCP boundaries, delegated IAM, root/emergency recovery, account lifecycle and offboarding. Fourteen local regression tests keep assignment joins, review time and coverage limits explicit; live account acceptance remains open.

- Reworked the core beginner route with stage-specific preflight, isolated contexts/copies, pinned Kubernetes inputs, stronger failure/HTTP/cleanup checks, and Git/Terraform validation runners. Added a Linux CI journey for the actual kind deployment and recovery sequence; independent beginner/platform validation remains open.

- Reviewed AWS security with nine new concepts, stronger IRSA/OIDC guidance, and a ten-test local policy-contract exercise. Added navigation for effective permissions, credentials, Pod Identity target roles/caching, KMS, secrets, audit/detection, and incident recovery; real account acceptance remains open.

- Upgraded the [RAG lab](knowledge/llm/rag/repository-lab.md) with paragraph-aware chunks, stemming, frontmatter and path search, concept-level ranking, OKF trust and freshness metadata, and an evidence-sufficiency check that makes `ask` refuse weak evidence.
- Added `scripts/evaluate-retrieval.py` and `tests/unanswerable-questions.yaml`, which score the golden cases and refusal in CI for the first time.
- Added the read-only `scripts/kb-mcp-server.py` with `.mcp.json`, and `scripts/report-knowledge-health.py` for area, trust, sourcing, and thin-page reporting.

- Expanded FinOps and AWS FinOps with eleven source-backed concepts, stronger allocation/tagging guidance, and a tested synthetic calculation lab.
- Added CI checks for exact cost reconciliation, credits, unit comparisons, and overlapping savings claims, while keeping real billing and workload acceptance explicit.

- Expanded Terraform with twelve focused concepts, two executable local labs, typed contract tests, workspace/refactor checks, and a signed/pinned local-provider alias exercise. CI runs the new labs with Terraform 1.17.1.
- Rechecked the original local Terraform lifecycle and replaced outline navigation with complete learning/operations routes while retaining remote/cloud evidence gaps.

- Expanded AWS networking to ten source-backed guides, including a read-only inspection lab, current NAT availability modes, private endpoints/DNS, connected-network choices, diagnostics, and stronger CloudFront/security guidance.

- Expanded Kubernetes troubleshooting to eleven source-backed guides covering Service/DNS, scheduling, images, persistent volumes, Gateway API/TLS, rollouts, crashes, APISIX, and kind.
- Added a section quality ledger and prioritized completion criteria that preserve already-completed work and distinguish documentation from runtime evidence.
- Corrected the RAG no-evidence walkthrough to generate a fresh query instead of retrieving its own documented test string.

- Ported the requested Istio, Kubernetes platform tools, manifest validation, IRSA, kro, observability/eBPF/Pixie, CDK, aggregation, RAG, and Ona/Gitpod learning series into the current OKF bundle, preserving newer Git/Terraform learning content.
- Added OKF source citations, catalog/discovery coverage, educational CI workflows, and lifecycle-aware RAG retrieval that preserves draft labels and excludes deprecated concepts.
- Added a tested read-only REST fallback for GitHub label checks, plus a publication audit and weekly maintenance priorities.
- Added ADR-0005 and a source-side website specification for a separate static reading site built from a reviewed, pinned knowledge-base revision.
- Added a content quality and expansion plan with page-level precision and
  explanation standards, phased coverage priorities, evidence rules, and
  reader- and AI-oriented measures.
- Added a complete indexed-section checklist to the content quality and
  expansion plan, covering every current knowledge-base topic route.
- Added a generated, deterministic knowledge catalog, golden retrieval cases, command-path validation, stricter OKF metadata rules, and CI checks for those quality gates.
- Added standalone Kubernetes fundamentals and Terraform local-state tutorial concepts so their learning outcomes carry searchable OKF metadata.
- Added reviewed-source foundation guides for safe `kubectl` inspection, Terraform concepts, and FinOps cost allocation.
- Added a post-OKF readiness review with current structural evidence, migration-integrity findings, and a phased plan for human and AI knowledge quality.
- Added a canonical `knowledge/` Open Knowledge Format v0.2 bundle with structured concept metadata, reserved indexes, migration history, strict validation, and CI coverage.
- Added a Diátaxis-oriented authoring profile, CC BY 4.0 licensing for curated knowledge and visual assets, and a migration guide for previous content paths.
- Added a `develop`-branch knowledge-base upgrade hub with feature, tool, skill, MCP server, and instruction indexes plus public-safe templates.
- Extended documentation validation workflow push triggers to cover the new `develop` branch.
- Added a live GitHub label checker for maintainers to compare `.github/labels.yml` with repository labels.
- Added fixture tests for issue-template and label-manifest validation behavior and wired them into CI.
- Added a versioned GitHub label manifest and extended issue-template validation so template labels must be declared before publication.
- Added repository labels for `validation` and `user-research`, then applied them to the KB-04 and KB-14 tracking issues.
- Added GitHub tracking issues for optional KB-04 AWS sandbox validation and KB-14 reader-test evidence.
- Added an external evidence request checklist for optional KB-04 AWS sandbox and KB-14 reader-test evidence.
- Added a reader test facilitator guide for KB-14 sessions, with a standard prompt, expected routes, scoring rules, hint guidance, and follow-up workflow.
- Added maintained issue-template validation with a local Python checker and GitHub Actions workflow.
- Added GitHub issue forms for KB-14 reader-test results and KB-04 Crossplane AWS S3 sandbox validation runs.
- Added a Crossplane AWS S3 lab validation template for future authorized sandbox runs, with version capture, identity checks, execution evidence, failure handling, cleanup proof, and publication-update guidance.
- Added a reader-test results template for KB-14 sessions, including task outcomes, blocker tracking, terminology feedback, privacy guidance, and follow-up actions.
- Completed the local Kubernetes beginner path author run with rootless Docker, kind, and kubectl; fixed the failing-image manifest so the exercise produces the intended `ErrImagePull` diagnosis and rollback flow.
- Added ADR-0003, deciding to keep repository Markdown navigation as the canonical publishing surface until reader testing shows a measured need for a searchable static site.
- Added a maintenance review queue with priority guide review dates, optional validation follow-ups, a reader-task testing protocol, and contributor navigation links.
- Added the first local beginner route with `start-here.md`, a local Kubernetes deployment learning path, exact Kubernetes exercise manifests, and a Terraform local-state lifecycle exercise.
- Added review-information blocks to ten priority operational guides covering Git recovery, Crossplane, Terraform, Kafka, Velero, and EKS deployment, with current source-review evidence and explicit integration-test limits.
- Added a processed-source ingestion register and contents navigation for long Git, K9s, and Crossplane reference pages.
- Added maintained local-link validation scripts, validator fixtures, CI wiring, manual workflow triggers, and explicit workflow permissions for documentation validation.
- Added visible article review-information standards to the writing instructions, templates, and contributor checklist.
- Corrected Git restore guidance, Kafka manual-commit example behavior, Crossplane temporary AWS credential examples, and the Markdown lint baseline.
- Added an actionable knowledge-base improvement plan with 15 work packages, dependencies, contributor instructions, quality criteria, evidence tracking, and maintenance targets; linked it from the roadmap and repository routing guides.
- Added a dated knowledge-base review covering structure, learning paths, technical spot checks, validation, maintenance, and prioritized improvements, with links from the root index and context map.
- Added Crossplane provider, managed-resource, Composition, Function, and Configuration package guidance; an ECR-backed application delivery platform API; Helm installation and lifecycle guidance; and Amazon ECR OCI/Helm operational guidance.
- Initial professional documentation scaffold for Git, Terraform, Kubernetes, AWS, cross-topic guides, templates, decision records, and repository maintenance files.
- MIT license.
- GitHub issue templates, pull request template, CODEOWNERS, and documentation validation workflows.
- AI agent context map with repository routes, editing rules, and validation expectations.
- Expanded Git command documentation with daily commands, common use cases, issue-solving commands, troubleshooting diagnostics, advanced commands, and a complete command catalog.
- Refactored Git command documentation for easier reading with smaller tables and examples outside table cells.
- Added AI documentation instructions for readable page structure, small tables, examples outside tables, explanations, risk notes, and validation expectations.
- Added GitHub Actions documentation covering concepts, workflow structure, commands, `uses:` actions, examples, common solutions, and security guidance.
- Expanded GitHub Actions `uses:` guidance with reference syntax, catalog navigation, action selection checks, and broader common-action coverage.
- Expanded Kubernetes and EKS documentation with daily `kubectl` commands, common and advanced command references, operational workflows, troubleshooting solutions, tricks, best practices, EKS operations, and AWS-focused deployment guidance.
- Added an agent instruction to commit and push completed documentation work after successful validation.
- Added an `eksctl` command reference for AWS-native EKS cluster, node group, add-on, access, Pod Identity, Fargate, networking, logging, and upgrade operations.
- Added an AI agent router with route selection, template choice, improvement workflow, link rules, validation, and deployment guidance.
- Added a raw Markdown source intake area with incoming and processed folders, ingestion instructions, and a raw topic template.
- Added a cloud provider hierarchy, moved AWS documentation under `cloud/aws`, and added initial Azure and Google Cloud indexes.
- Added initial topic indexes for security, FinOps, DevOps, programming languages, MLOps, AI, AI agents, LLM, ML, and solutions architect content.
- Added ADR-0002 for source ingestion and expanded topic taxonomy.
- Ingested raw source guides into curated articles for CDN and edge delivery, APISIX, Kafka, stateful AWS design, Crossplane, GitOps, MongoDB, OIDC, EKS workload identity, tooling clusters, `kind`, and CRDs.
- Added a top-level databases section for Kafka, MongoDB, and database model decision guidance.
- Improved the root README knowledge-area table to show principal areas with their current subtopics.
- Promoted Crossplane into its own Kubernetes subtopic and updated canonical links.
- Expanded the Crossplane section with managed-resource lifecycle, provider authentication, composition, local AWS S3 lab, production GitOps and operations, troubleshooting, and AWS architecture guidance.
- Added deeper Crossplane professional-practice guidance, an end-to-end AWS resource workflow, and a dedicated Crossplane references page.
- Added Crossplane deployment-pattern guidance for multi-resource YAML, Terraform-style loop equivalents, resource references, selectors, and XR status patching.
- Added a Crossplane component-model guide defining XRDs, XRs, Compositions, Functions, Configuration packages, MRDs, MRAPs, Operations, Usages, EnvironmentConfigs, package revisions, and package runtime controls.
- Added a Terraform modules versus Crossplane reusable platform APIs comparison with Configuration package examples.
- Ingested additional processed source guidance into focused articles for CDN caching and multi-CDN operations, APISIX architecture and policy, Kafka lag/replay and delivery guarantees, AWS stateful design, Flux/GitOps operations, MongoDB validation and scaling, OIDC/EKS identity, and tooling/kind workflows.
- Expanded the ingested topic set with deeper explanations, component maps, request and reconciliation flows, examples, troubleshooting checks, and official reference links across edge/CDN, APISIX, Kafka, AWS state design, GitOps, MongoDB, OIDC/EKS identity, tooling clusters, and `kind`.
- Improved navigation for APISIX, Flux, GitOps, Akamai, CloudFront, and CDN content with root-level fast paths, topic-specific index paths, and cross-topic guide navigation routes.
- Added a top-level migrations section with a Velero guide covering Kubernetes backup, restore, S3-compatible storage, EBS and CSI snapshots, File System Backup, cluster migration, disaster recovery, runbooks, and troubleshooting.
- Expanded Velero fundamentals, architecture, storage, installation, backup and restore workflows, migration planning, runbooks, and troubleshooting with beginner-to-operations explanations, concrete YAML examples, EKS/S3/EBS configuration, volume backup trade-offs, GitOps migration guidance, and AKS-to-EKS cross-cloud migration guidance.
- Added a Velero possible integrations guide with a GitHub Actions pipeline pattern, operation instruction file, OIDC and EKS access requirements, backup and migration modes, full-cluster resource backup option, and supporting Velero configuration examples.
- Added Crossplane knowledge-base coverage under the canonical Kubernetes Crossplane section, including fundamentals, deployment workflows, examples, XRDs, Compositions, and Terraform comparison guidance.
- Consolidated the requested Crossplane VPC example into the canonical `kubernetes/crossplane` section and cleaned up duplicate top-level Crossplane navigation.
- Split Crossplane XRD/XR and Composition guidance into separate AWS-focused sections.
- Added an AWS VPC Crossplane example with a `PlatformNetwork` XRD, XR call, and multi-resource Composition.
- Added a dedicated Terraform vs Crossplane comparison explaining what Crossplane solves beyond Terraform's run-based workflow.
- Added AWS compute coverage for Amazon ECS fundamentals, ECS versus EKS decision guidance, and full-platform EKS-to-ECS migration planning.
- Added AI guidance for MCP, custom tools, Markdown knowledge-base management, skills, retrieval, and OKF v0.2 bundles.
- Split AI tooling into a dedicated section with focused guides for MCP, Claude and Codex tools, and agent knowledge-base management.
- Expanded OKF guidance with clearer purpose, consumption model, field details, attestation behavior, and a platform-operations bundle scenario.
- Added a provider-neutral cloud solutions section with blue-green deployment guidance, recognition signals, service maps, risks, and official references.
- Added a K9s guide for Kubernetes terminal UI navigation, common views, inspection workflows, filters, aliases, hotkeys, plugins, and safe read-only use.
- Added a Crossplane beginner guide explaining XRDs, Compositions, XRs, composition selection, naming rules, and the Terraform module-call analogy.
- Added a beginner Bootstrap and bootstrapping concept guide covering the frontend toolkit, class meanings, startup processes, project setup, and infrastructure bootstrapping.
- Added a Proof of Concept guide under solutions architect with vocabulary, scope, success criteria, deliverables, examples, risks, and review guidance.
- Added a GitHub Actions pipeline failure report and validation hardening for Markdown lint, link checking, and action runtime warnings.
- Added an agent-first knowledge-base reference architecture under AI tooling, covering OKF v0.2, knowledge standards, Git-backed corpus design, retrieval budgets, provenance, freshness, security, governance, evaluation, and a conformant public-safe OKF example bundle.
- Added Apigee API management coverage under Google Cloud and SonarQube code quality plus GitHub integration coverage under DevOps, with root fast paths and glossary entries.
- Added a content-only CI/CD process guide requiring documentation changes to land in `main`, with validation-focused checks, no required human review for normal content changes, and branch cleanup guidance.

### Changed

- Added a source-linked status check to the Claude Code marketplace brief.

- Explained how archived S3 versions affect recovery and download timing.

- Added a source-linked PostgreSQL and MongoDB order-model comparison.

- Clarified Kafka replay preconditions and retention limits with the official consumer group operations reference.

- Added a Kafka transaction outcome matrix with the official delivery semantics reference.

- Clarified Kafka consumer commit positions and lag interpretation with the official consumer API reference.

- Clarified MongoDB schema examples, TTL behavior, and explain-plan interpretation with official citations.

- Clarified Kubernetes dry-run admission and authorization behavior using official references.

- Clarified Deployment pod selection and source prefixes in the daily kubectl logging example.

- Clarified Kubernetes rollout previews, revision-aware waits, and rollback boundaries with official sources.

- Clarified reset and cleanup boundaries in the Git issue-solving guide with official citations.

- Added official Git citations and a verified staged-versus-working-tree example to Daily Git commands.

- Added an official OKF freshness boundary example and recorded a catalog source coverage snapshot.

- Updated the standards landscape to cite the RDF 1.2 draft and versioned OpenAPI and AsyncAPI specifications.

- Added official sources and synthetic retrieval access checks to the AI knowledge-base governance guide.

- Added official tool and skill citations and a Claude Messages versus OpenAI Responses tool-result comparison.

- Added structured upstream citations to the OKF, MCP, and knowledge-base entry guides.

- Clarified the Java patch brief and linked directly to the CISA bulletin and Oracle Java risk matrix.

- Require claim-level official sources when adding or updating knowledge content.

- Clarified the EU AI Act brief with the separate December content-marking deadline.

- Made `knowledge/` Markdown-only by moving runnable lab files to `examples/`, moved the sample OKF bundle out of the reader corpus, and removed the duplicate `maturity` field.

- Removed empty placeholder sections, moved root planning documents into `governance/` (archiving superseded plans), and replaced the scattered plans with a single roadmap.

- Replaced the separate OKF, link, Markdown, and issue-template workflows with the repository gate.

- Split six pages over 2,900 words into focused pages, pointed knowledge links at lab tutorial pages, and replaced AWS Well-Architected links moved by the 2026-11-16 documentation reorganization.

- Expanded the stable Git undo-and-recovery guide with official Git source
  records, safer decision paths, expected results, untracked cleanup guidance,
  reflog recovery, and updated maintenance evidence.
- Expanded the stable Terraform state-management guide with official Terraform
  state, backend, locking, sensitive-data, plan, and state-command sources,
  plus safer state-command, drift, and recovery guidance.
- Expanded the stable Terraform core workflow guide with official command
  sources, expected results, saved-plan handling, provider lock-file review,
  CI validation boundaries, and stop signals.
- Reframed KB-04 AWS sandbox execution and KB-14 reader sessions as optional validation follow-ups instead of blockers for the documentation-scope improvement plan.
- Recorded the KB-04 local preflight environment audit: Docker CLI is present, but no Docker daemon or required Kubernetes/AWS CLIs are available in the workspace.
- Linked maintenance-queue follow-up entries to the latest validated baseline comments on the KB-04 and KB-14 tracking issues.
- Clarified validation and reader-test issue form commit placeholders so future evidence submitters record the current commit under test.
- Updated the external link-check exclusions to skip the official Crossplane documentation domain after repeated GitHub runner connectivity failures, while keeping local link and fragment validation active.

### Fixed

- Retrieval now indexes `start-here.md` and decision records, and no longer indexes navigation-only pages, or the synthetic OKF example whose reviewers would have appeared as human-reviewed evidence.
- Corrected the OKF guide's outdated statement that this repository is not an OKF bundle.
