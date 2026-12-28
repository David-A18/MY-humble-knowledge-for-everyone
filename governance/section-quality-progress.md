# Section quality progress

## cert-manager lifecycle review

Reviewed official cert-manager documentation plus pinned 1.22.0 API/controller source on 2026-12-28. Expanded the existing explanation and added [renewal/recovery guidance](../knowledge/kubernetes/applications-and-tools/platform-tooling/certificate-renewal-and-recovery.md). Two example objects passed kubeconform 0.8.0 validation against the SHA256-verified 1.22.0 CRD asset (`176cc64b25b0fe068bc2e5f474d29e0e2f11114d1cc9e313dd5e5035be48cf1c`). The SHA256-verified cmctl 2.7.0 Windows executable supplied client-version and renew/status help evidence, including explicit context/namespace flags. These are schema/help checks only. Issuance, renewal, private-key changes, served TLS identity, trust, revocation, consumer reload and cleanup remain unexecuted. Concepts stay draft/unassigned. Storage/snapshot recovery and other pending platform chapters remain open.

Required local checks passed 24/26 both before and after the documentation changes. The same existing Windows executable-bit fixture failure and absent GitHub `dependencies`/`moderation-review` labels remain limitations. Bundle/catalog, links/anchors/reachability, Markdown lint, moderation and retrieval checks passed. All 16 cited source URLs returned HTTP 200 after semantic review. Temporary tooling dependencies had expired and were restored in an isolated cache; their initial import failures were environment failures, not repository findings.

## Vault and GitOps encryption review

Reviewed official Vault v2.x authentication/API, policy, KV, lease, integration and hardening documentation plus SOPS 3.13.3, age 1.4.0, kubeseal 0.41.2 and Flux references on 2026-12-17. Expanded the two existing concepts and added the [local encryption tutorial](../knowledge/kubernetes/applications-and-tools/platform-tooling/gitops-encryption-lab.md). The [actual Windows report](../examples/kubernetes/applications-and-tools/platform-tooling/gitops-secrets/local-evidence.json) records 21 passing checks with Python 3.13.17 and OpenSSL 3.5.7. The exercise uses default hybrid age identities, checks missing/wrong identities and metadata integrity, distinguishes recipient rewrapping from reencrypting payloads, retains historical access evidence, tests strict/namespace-wide/cluster-wide scopes and restores synthetic key backups. Private files are removed. Official release assets are SHA256-pinned; the existing secret workflow adds Linux/Windows jobs, whose actual results must be inspected per revision. No Vault server, TokenReview, Flux/KMS access, controller restore or real credential authority is inferred from this local exercise. Concepts remain draft/unassigned. cert-manager, storage/snapshots and other unreviewed catalog topics remain open.

Required local checks passed 24/26. The existing Windows executable-bit fixture failure and absent live GitHub `dependencies`/`moderation-review` labels remain separate limitations; validators were not weakened. Markdown lint, local links/anchors/reachability, bundle/catalog, moderation and retrieval checks passed. All 20 cited source URLs returned HTTP 200 after their content was reviewed. The checked installer also downloaded and verified the Windows release assets, and the same 21 assertions passed with those installed tools.

## Platform secret-delivery review

Reviewed secret-management patterns, ESO 2.15.0 API/lifecycle/fake-provider sources, and CSI Driver 1.6.2 rotation/sync documentation and runtime flags on 2026-12-14. Expanded the three concepts and added a [synthetic ESO delivery tutorial](../knowledge/kubernetes/applications-and-tools/platform-tooling/secret-delivery-lab.md). Local Windows rendering passes with Helm 3.19.1/Python 3.13.17; this does not execute reconciliation. The checksum/image-pinned Linux workflow is prepared for kind 0.33.0/Kubernetes 1.37.0. Required local checks passed 24/26; the existing Windows file-mode fixture and missing live dependencies/moderation-review labels remain separate limitations. All 15 source URLs returned HTTP 200. The [hosted run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/49244958661) passed all nineteen checks at source revision `4938bc3`. The [runtime report](../examples/kubernetes/applications-and-tools/platform-tooling/secret-delivery/runtime-evidence.json) records actual Python 3.13.18, PyYAML 6.0.3 and Docker 28.0.4 plus pinned tools/controller. It verifies file adoption with stale startup values and unchanged consumer identity, intentional restart, missing-key/Retain behavior, refresh-policy triggers, a controller Pod-deletion outage and recovery, Owner/Orphan lifecycle and namespace/cluster/private-file cleanup. This is synthetic fake-provider evidence; real provider authentication/revocation plus CSI runtime remain open. No human owner or stable status was invented. Other platform-tooling concepts remain pending in this cycle.

## CDK fundamentals and lifecycle review

Reviewed the remaining three CDK concepts against official AWS, Terraform and Crossplane references on 2026-12-13. All five CDK concepts now have a focused source-review pass in this cycle, with draft/unassigned status retained. The new [local identity evidence](../examples/cloud/aws/cdk/local-identity-evidence.json) records seven passing checks on Node 24.24.0/aws-cdk-lib 2.275.0: all five security contracts pass while rename/move variants change bucket and policy IDs; a `Default` wrapper preserves this example's resource map; retention is per resource; temporary assemblies are removed. CLI 2.1146.1 help confirms reviewed diff methods and refactor options. AWS-backed previews, bootstrap, deployment, authorization, replacement, rollback and cleanup were not executed. The paired mutation lab remains intact. Required local repository checks pass 24/26; the existing Windows executable-bit fixture and missing live dependencies/moderation-review labels remain separate limitations. All 23 cited source URLs respond successfully. Python transitive locking, SDK upgrade comparisons and account-backed lifecycle drills remain open.

## CDK assertion regression coverage

The October audit already recorded successful paired synthesis and assertions. On 2026-12-13, both original tests were reproduced accepting narrowed TLS policies: restricted principal, bucket-only resource coverage, and an additional endpoint condition. The shared contracts now match the full required deny statement and bucket attachment. The [local report](../examples/cloud/aws/cdk/local-contract-evidence.json) records exact resource equivalence, sixteen rejected mutations and three accepted fixtures in each language, malformed-input execution failures and temporary-directory removal on Windows, Node 24.24.0 and Python 3.13.17. Source hashes identify the tested files. The paired tutorial and assertion explanation have official source review; the other three CDK concepts remain pending. An active synthesis-only workflow runs the same driver. Required local checks: 24/26 pass; the existing Windows POSIX file-mode fixture and missing live dependencies/moderation-review labels remain separate limitations. Python transitive locking, SDK upgrade comparisons and account-backed authorization/deletion/replacement remain open. No AWS infrastructure was provisioned and no draft was promoted.

## Collector outage precondition

The main run at add2e6f exposed a Service propagation race: the expiry span reached the backend despite empty EndpointSlices, so no drop could occur. The runner now rejects a running backend as an outage, scales it to zero, requires Pod deletion before each outage send, archives synthetic debug logs, and checks distinct replacement UIDs. Retry expiry is now bounded at sixty seconds to allow restart recovery; all original delivery/drop and cleanup assertions remain. Official proxy, Pod lifecycle, scale/wait and versioned exporter-helper references reviewed on 2026-12-11. Three sender contracts and 24/26 required local checks pass; the existing Windows file-mode fixture and missing live labels remain limitations. The [guarded run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/48884011239) passed all twelve assertions, including rejecting a running backend, completed Pod deletion before outage sends, three distinct backend Pod UIDs, actual retries and a drop, recovery and cleanup. The [new report](../examples/kubernetes/observability/pod-outage-evidence.json) preserves this revision separately from the original selector-based evidence. No draft was promoted.

## Kafka aggregation runtime

Reviewed Kafka 4.0, kafka-python 2.2.15, Python 3.13 SQLite and Kubernetes storage sources on 2026-12-11. Added a private-kind lab for concrete totals/late records, consumer replacement, broker PVC recovery, a crash between SQLite and Kafka commits, duplicate replay and storage/cluster cleanup. Seven offline contracts and 24/26 required local checks pass. The existing Windows executable-bit fixture and missing live dependencies/moderation-review labels remain separate limitations. The first eleven-check runtime run passed; a stronger container-ID assertion then exposed a consumer process restart during broker outage. The sample now rebuilds retryable Kafka clients with auto-commit disabled and retains fatal input/authorization behavior. The [hosted run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/48877914198) passed all eleven assertions on Kafka 4.0.0, kafka-python 2.2.15, Python 3.13.18, Docker 28.0.4, Kubernetes 1.34.0, kind 0.30.0 and kubectl 1.34.1. It verified the state/offset mismatch after exit 73, duplicate replay, an unchanged consumer container across broker outage, exact final totals/late count, committed offset 12, and volume/cluster cleanup. The report retains the exact source revision. No concept was promoted from draft.

## Collector delivery and failure lab

Reviewed official OTLP, Collector configuration and versioned 0.139.0 exporter sources on 2026-11-30. Replaced the manual backend-failure suggestion with a private-kind runner that checks named downstream spans, reconnect-before-expiry, retry exhaustion, gateway outage/restart and cleanup. Fixed the command working directory. The three mocked sender contracts pass locally. Twenty-one of twenty-three required local checks pass: the existing POSIX executable-bit fixture fails on Windows, and the live GitHub label check still reports missing dependencies and moderation-review labels. The [hosted pull-request run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/46400291633) passed all ten assertions on Collector 0.139.0, Kubernetes 1.34.0, kind 0.30.0, kubectl 1.34.1, Docker 28.0.4 and Python 3.13.18. The [runtime report](../examples/kubernetes/observability/runtime-evidence.json) records downstream delivery, reconnect-before-expiry, retry exhaustion, gateway outage/restart and complete cleanup. The first run exposed nullable EndpointSlice endpoints; the runner now handles that empty API state. No concept was promoted from draft.

## Catalog source coverage on 2 December 2026

Compared the published catalogs at `ae7a845` and `a0368c2` by counting
concepts with at least one entry in `source_ids`. Total concepts rose
from 307 to 318. Concepts with source IDs rose from 178 to 199.

| Area | Earlier concepts with sources | Current concepts with sources | Current concepts without source IDs |
| --- | ---: | ---: | ---: |
| Kubernetes | 51 of 96 | 55 of 96 | 41 |
| Cloud | 49 of 64 | 50 of 65 | 15 |
| Git | 6 of 23 | 11 of 26 | 15 |
| Cross-topic guides | 9 of 19 | 9 of 19 | 10 |
| Migrations | 3 of 12 | 3 of 12 | 9 |
| Databases | 2 of 12 | 8 of 15 | 7 |

Use the counts to prioritize source review, starting with reader-facing
Kubernetes material. A missing source ID can coexist with links in the
article body. A recorded ID only shows that the catalog has a source
reference. Review each material claim against its upstream source.

## Catalog source coverage snapshot

Compared published commits `f40a85a` and `ae7a845`. The catalog grew from
300 to 307 concepts, and concepts with structured source IDs grew from 165
to 178. AI tooling rose from 0 of 10 to 6 of 10. These counts measure
metadata presence. A source ID alone gives no evidence that each claim was
reviewed. Kubernetes and Git have the largest remaining counts of concepts
without source IDs.

## AI tooling source attribution

Reviewed the upstream OKF source model and versioned MCP protocol, tool, and
resource specifications. Added structured sources and claim-level citations to
three AI tooling guides. Runtime behavior was outside this source review.

## Git range-diff review

Git 2.55.0 on Windows paired the unchanged rebased patch. It displayed a
one-line rewrite as removal and addition at the default matching cost, then
paired it and showed the edit at creation factor 100.

## actionlint workflow syntax

The checksum-verified actionlint 1.7.12 Windows binary rejected a misspelled
runner key and accepted the corrected workflow. The rehearsal exercised the
static syntax check. It did not dispatch the example to GitHub Actions.

## ShellCheck quoting and CI

Reviewed the upstream ShellCheck manual and SC2086 reference. The checksum-verified
0.11.0 binary flagged the bad fixture, passed the corrected fixture, and the
corrected script printed the expected single line on Ubuntu under WSL.

## jq and yq configuration checks

Reviewed the official jq and both yq project references. Executed direct
JSON and YAML assertions and YAML-to-JSON conversion with jq 1.8.1 and
Mike Farah yq 4.47.2 on Ubuntu under WSL. Tested both false-result exit statuses.
Kislyuk yq was source-reviewed.

## Docker Compose configuration

Reviewed Docker's configuration, merge, and interpolation references. Docker
Compose v2.39.4 on Ubuntu under WSL verified merged values, shell precedence,
and failure for a missing required variable. Containers were not started.

## Git bisect regression troubleshooting

Reviewed the Git bisect, worktree, and show references. Git 2.53.0 on Ubuntu
under WSL found the expected regression in a three-commit fixture and verified
reset and worktree cleanup. Merge history and skipped candidates were not
exercised.

## Stern log troubleshooting

Reviewed command semantics against the Stern v1.35.0 and Kubernetes references.
Verified the checksum, version and flags of the Windows AMD64 Stern binary.
Cluster log-stream behavior remains source-reviewed.

## 2026-11-25 Route 53 hybrid DNS

Reviewed AWS sources for inbound and outbound forwarding, rule selection,
and query logging. The troubleshooting guide records test points and expected
observations. Account-backed DNS and failover evidence remains open.

## 2026-11-25 RAG grounding evaluation

Five synthetic cases retrieved their required evidence. Three passed the
lexical coverage gate. Fixed answer controls distinguished supported citations
from wrong-source, missing, invented-duration, and reversed-period answers.
A CPU run with Qwen3-0.6B Q8_0 and llama.cpp b12651 produced no accepted
answers on the three cases sent to generation. All three failed the
citation-format check. The two low-coverage queries were refused before
generation.

## 2026-11-25 Terraform state lock recovery

Terraform 1.17.1 on Windows reproduced contention via two clients and a
loopback HTTP backend. Recovery preserved the saved state byte for byte,
and a subsequent apply took and released a fresh lock. S3 recovery and
hosted runner evidence remain open.

## 2026-11-25 landing content batch

Source-reviewed the Kubernetes minor upgrade guide and two platform news
briefs. OKF, local links, Markdown lint, moderation, catalog freshness and
retrieval thresholds passed. The repository-policy fixtures passed under
WSL Ubuntu. The live labels check still reports `dependencies` and
`moderation-review`; the content policy lists their advance creation as
optional. The cluster rehearsal and website route verification remain open.

Review snapshot: 2026-11-23. This ledger tracks the ongoing section-by-section quality pass. A reviewed section has had its index and direct concepts inspected; it does not imply that its child sections, runtime examples, or every technical claim are production verified.

## 2026-11-25 Kubernetes compatibility rehearsal

The hosted [local learning journey](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/45591858699)
passed the removed-API checks on separate Kubernetes 1.31.6 and 1.32.2
kind clusters. It verified the shared baseline object, the legacy request
failure on the target, recovery via the supported API, and cluster cleanup.
In-place upgrade and state migration remain separate exercises.

## Current batch: kro composition and lifecycle lab

Reviewed the local tutorial, its index and runnable fixtures on 2026-11-23. Corrected repository-root command paths after the examples migration. Pinned the raw controller installation by release SHA256, added the required aggregated ClusterRole and defined Deployment readiness using the current observed generation, updated replicas and available replicas. Source references target the kro 0.9.4 installation, readiness, access-control, schema and deletion documentation. The other four kro concepts remain pending review.

The [pull-request run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/45145546874) passed eleven runtime assertions. The [retained report](../examples/kubernetes/applications-and-tools/kro/runtime-evidence.json) identifies its source revision and pull-request event. It records kro 0.9.4, kind 0.30.0, kubectl 1.34.1, Kubernetes 1.34.0, Docker 28.0.4 and Python 3.13.18. The lab verified definition/API readiness, actual Service HTTP and endpoint status, invalid-instance rejection, scaling, Service recreation, failed-image graph readiness, recovery, parent deletion, namespace deletion and cluster/node cleanup. An initial run exposed an underscore in the temporary cluster name. The runner now normalizes the name before creation.

Local validation passed 21 of the 23 prescribed commands. The executable-bit policy fixture fails on Windows because its setup uses POSIX file permissions. It passes in the hosted Linux gate. The live label comparison reports two existing missing labels, dependencies and moderation-review. The repository gate and trusted scan passed for the initial PR revision. The next revision's link job encountered transient connection failures on existing Kubernetes/Kyverno references. Final publication still requires the current gate and trusted status.

Collector signal delivery and failure recovery are now recorded above. kro graph upgrades, external-reference retention and tenancy permissions remain follow-ups. No concept was promoted from draft.

## Previous batch: Istio sidecar security lab

Reviewed the lab and its runnable fixtures on 2026-11-16 and kept the existing concept URL. The [Istio sidecar lab](../knowledge/kubernetes/applications-and-tools/istio/security-lab.md) now runs in a private kind cluster with checksum-pinned tools and workload image digests. Source review covered installation, release compatibility, PeerAuthentication, RequestAuthentication and AuthorizationPolicy. The local fixture check verified the synthetic JWT signature and matching JWKS with cryptography 46.0.3.

The [develop run](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/43842768767) passed on Istio 1.32.0, Kubernetes 1.34.0, kind 0.30.0, kubectl 1.34.1, Docker 28.0.4 and Python 3.13.18. It verified enrollment, baseline connectivity for all three clients, plaintext rejection under STRICT, JWT-only acceptance of missing credentials, malformed-token HTTP 401 and the combined policy's HTTP 200/403/403/401 matrix. Both namespaces, the cluster and its node containers were removed. The first run found a CLI version-output parsing error before cluster creation. The runner now checks the structured version field.

All ten hosted workflows passed for the linked develop revision. The other Istio chapters remain in the section review queue. Ambient waypoint behavior, certificate rotation and production rollout still need runtime evidence. The next disposable lab target is kro composition and lifecycle.

## Previous batch: manifest validation and regression

Reviewed all five direct concepts and all three section indexes. The route now explains source/render/live/behavior boundaries, tool-specific exit statuses, immutable schema coverage, field ownership, secret-bearing output and cleanup. Existing URLs are preserved and no draft was promoted. The catalog remains 276 concepts; no new knowledge directories were needed.

Official Kubernetes, dyff, kubeconform, Conftest, Helm/Helm Diff, kind and versioned Chainsaw sources reviewed on 2026-11-10. Added checksum-pinned Linux tools, a Kustomize fixture, eight actual source-tool assertions and thirteen private-cluster assertions. The existing fixture test is explicitly a declaration contract, not proof that `containerPort` starts a listener.

Executed locally: Python 3.13.17/PyYAML 6.0.3, Git 2.55.0.windows.2, dyff 1.12.0, kubeconform 0.8.0 and Conftest 0.71.1/OPA 1.21.1. Text order differs, semantic order does not; target port differs; all four known objects validate despite wrong routing; invalid replicas and missing custom schema fail specifically; ownership allowed/denied cases pass. Cluster/Python/YAML syntax checks are not runtime evidence. Hosted execution is recorded for [develop integration 73d0ac0](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/42804065069): all eight offline and thirteen cluster checks pass. The [retained report](../examples/kubernetes/applications-and-tools/manifest-validation/runtime-evidence.json) records Docker 28.0.4, kind 0.30.0, kubectl 1.34.1, Kubernetes 1.34.0 and Chainsaw 0.2.15, node/schema pins, actual diff error status 2 and HTTP failure status 1. Both Chainsaw outcomes and all namespace/cluster/container absence checks pass. The live work exposed and repaired the pinned kubectl external-command argument behavior and the preexisting Chainsaw namespace binding; these are now explained in the guides. Documentation/report-record edits do not change executable behavior; future revisions still need their own CI.

The Linux gate creates an isolated kind 0.30.0/Kubernetes 1.34.0 cluster with private kubeconfig, tests live statuses and no-persistence, actual healthy/broken/restored Service behavior, the same Chainsaw test with positive/negative inputs, and namespace/cluster/container cleanup. Helm/Helm Diff releases, GitOps controllers, CRD admission, multi-node/platform and independent reader cases remain follow-ups. Next focused batch: Istio security identities/JWT/mTLS runtime acceptance.

### Manifest validation

| Check | Recorded result |
| --- | --- |
| Required repository checks | All fifteen commands pass, including live GitHub label comparison. |
| Markdown and navigation | 439 Markdown files lint cleanly; relative paths, heading anchors, indexes and reachability pass. |
| Catalog and definitions | 276 concepts, 110 indexed directories, reproducible catalog and 103 valid retrieval definitions. |
| External URLs | All 567 URLs in the complete scan return HTTP 200 after redirects; two subsequently added implementation/command references were also checked successfully. External fragments are outside this check. |
| Main retrieval smoke | All eight new questions retrieve the intended concept in the top five chunks; an absent token returns `NO_EVIDENCE`. |
| Develop-engine compatibility | Separate develop engine: expected route in top three for 102/103 and top five for 103/103; unanswerable refusals 18/20. Existing sensitive-Terraform top-three miss remains. These are not scores for the older main engine. |
| Local execution | Fixture contract plus eight actual source-tool assertions pass with the versions stated above; no local cluster runtime is inferred. |
| Hosted gate | All nine workflows pass for develop integration 73d0ac0, including the new actual API/request/Chainsaw lab. All eight offline and thirteen live assertions pass; the linked report records exact versions/statuses and cleanup. |

## Previous batch: AWS governance and human access

Replaced the empty governance outline with ten focused guides and an inventory-reconciliation tutorial. The three indexed governance directories now route account/OU design, Identity Center/SAML/SCIM, permission sets versus IAM account access manager, CLI sessions, organization guardrails, delegated IAM, root/emergency recovery, account vending/retirement, access review/offboarding and diagnosis. Existing IAM/security and EKS comparison URLs remain separate routes. All new concepts are draft/unassigned.

AWS primary sources reviewed on 2026-11-10. Important boundaries include organization versus account Identity Center instances; assignment templates versus existing-role mappings; customer-managed policy dependencies and generated-role ARN churn; inherited SCP versus supported resource-side RCP scope; management-account and service-linked-role exceptions; centralized member-root access; independent outage dependencies; and interactive/application/issued IAM session lifetimes.

Executed the synthetic Python 3.13.17 snapshot report and fourteen regression tests. Four source assignments expand to three unique user/account/set rows while retaining both direct/group paths for one person. Seven expected review findings remain visible. Tests cover duplicates, unknown references, disabled users, provisioning uncertainty, exact expiry/current/future review rules, incomplete/stale/future input, type/time-zone handling, exit codes and unchanged fixture bytes. The report explicitly does not evaluate IAM, other access models, issued sessions or actual cloud collection completeness. The teaching SCP example parses as JSON only.

No AWS CLI version, account API, login, assignment/policy mutation, root session, account creation/closure or revocation was executed. The existing AWS security example workflow now also runs the reconciliation tests/report on Linux; inspect the exact revision's hosted outcome. Real collection/adapters, authorized positive/negative requests, staged guardrail/provisioning changes, recovery and old-session containment remain explicit acceptance follow-ups.

### Governance validation

| Check | Recorded result |
| --- | --- |
| Required repository checks | All fifteen validator/test commands pass, including live GitHub label comparison. |
| Markdown and navigation | 439 files lint cleanly; relative targets, heading fragments, parent indexes and reachability pass. |
| Catalog and retrieval definitions | 276 concepts; reproducible catalog; 95 retrieval definitions validate. |
| External URLs | 567 unique linked/source URLs checked: 564 returned HTTP 200 after redirects/rechecks. Three existing GitHub references (OKF specification, configure-aws-credentials, actions/cache) returned HTTP 504 from this host on recheck; no newly added URL failed. Keep CI's hosted external-link outcome separate and do not weaken exclusions. |
| Main retrieval | All sixteen new governance questions retrieve an expected route in the top five chunks; a fresh absent token returns `NO_EVIDENCE`. This is lexical retrieval evidence, not model-answer quality. |
| Develop-engine compatibility | Against these content changes, the separate develop engine returns an expected route in the top three for 94/95 cases and top five for 95/95; unanswerable refusals remain 18/20. The existing Terraform-sensitive-values top-three miss remains explicit. These are not scores for the older main engine. |
| Synthetic execution | Python 3.13.17 report and fourteen tests pass; teaching policy JSON parses. No cloud authorization, collection completeness or session revocation is inferred. |
| CI change | The existing AWS security example workflow also runs the inventory tests/report on Python 3.13 in Linux. Check the exact revision's hosted result. |

## Previous batch: core beginner journey

Reviewed Start here, the local Kubernetes walkthrough and support files, Kubernetes fundamentals, and the beginner Terraform lifecycle. Added one preflight concept; retained established URLs and kept cross-topic/root review status partial because this is a selected reader journey, not a review of every direct concept. Kubernetes fundamentals and the local support directory are reviewed; broader Kubernetes examples remain pending.

Official kind, Kubernetes, Git, NGINX and Terraform sources reviewed on 2026-11-10. The route now distinguishes shell/client/runtime prerequisites, explicit private kubeconfig targeting, Git index versus files versus live API/state, Service ClusterIP/DNS versus Pod port-forwarding, image-not-found diagnosis versus unrelated network failure, CLI input versus persisted configuration, and verified task-owned cleanup. kind/node/kubectl retain a fixed historical teaching baseline; the workload uses a reviewed NGINX 1.30.6 Alpine registry digest.

Executed Git 2.55.0.windows.2 and Terraform 1.17.1 runners locally with Python 3.13.17. Git checks staged diff, unstaging without content loss, byte-for-byte restoration and unchanged HEAD. Terraform checks one create, no-change/changed statuses, in-place update with stable ID, chosen output, non-persisted CLI override, destroy and empty managed state. Both remove their temporary copies. The Windows host cannot execute Kubernetes: Docker/kind are absent and installed kubectl is denied execution.

The new Linux workflow installs checksum-checked kind/kubectl, then runs the actual healthy deployment, two ready endpoints, cluster DNS/Service HTTP, separate Pod port-forward HTTP, an observed image-not-found error and failed rollout, continued old-Pod service, rollback, and namespace/cluster/node-container cleanup. Hosted success must be inspected for the exact revision; syntax/static checks do not prove this execution.

Hosted execution recorded on 2026-11-10: [content revision c7d9d02](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/42794513544) and [develop integration 461201e](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/runs/42794447314) both passed the live journey. Reports record Docker 29.4.2, kind v0.30.0 (Linux amd64), kubectl v1.34.1, Kubernetes v1.34.0, the pinned node/workload digests, and all six runtime assertions true. The later evidence-record edit changes documentation only; each publication still checks CI for its own revision.

Remaining evidence: independent beginner sessions, native Windows/WSL/macOS/rootless repetition, accessibility/setup feedback, and cloud integration handoffs with authorized identity/cost/cleanup. No AWS resources or user workload were created; the broader cloud journey is not completed by local CI.

### Beginner journey validation

| Check | Recorded result |
| --- | --- |
| Repository checks | All fifteen required validator/test commands pass, including live GitHub label comparison. |
| Markdown and navigation | 426 files lint cleanly; relative targets, heading fragments, parent indexes, and reachability pass. |
| Catalog and retrieval definitions | 265 concepts; reproducible catalog; 79 retrieval definitions validate. |
| External URLs | All 543 checked unique linked/source URLs returned HTTP 200 after redirects; external fragments were not tested. |
| Main retrieval smoke checks | All seven added questions and three existing Git/Kubernetes/Terraform journey questions retrieve an expected route in the top five chunks; the previously missed local Kubernetes question now starts with its tutorial. A fresh absent token returns `NO_EVIDENCE`. |
| Develop-engine compatibility | Using the separately maintained develop RAG engine against these content changes gives hit@3 78/79 and hit@5 79/79; unanswerable refusals remain 18/20. Those scores do not describe the older main engine or model-answer quality. The remaining top-three miss is the existing Terraform-sensitive-values case. |
| Local execution | Git recovery and beginner Terraform lifecycle pass with the versions and boundaries stated above. |
| Hosted runtime gate | Both linked runs pass all six assertions: ready endpoints/cluster Service HTTP, Pod port-forward HTTP, actual image-not-found/failed rollout with old Pods serving, recovered image/endpoints/HTTP, namespace deletion, and cluster/node-container deletion. Future revisions require their own hosted result. |

## Previous batch: AWS security

Reviewed the four existing security concepts and index, strengthened OIDC/IRSA credential and policy boundaries, and added nine concepts including the local policy-contract tutorial. The three indexed security directories now route effective permissions, credential/session lifecycle, Pod Identity operations, KMS, secrets, CloudTrail/detection, AccessDenied diagnosis, and incident response. New and revised concepts remain draft/unassigned. The broader governance/human-access section is still pending.

AWS primary sources reviewed on 2026-11-10. Current Pod Identity target-role chaining and cache behavior are explicit; the source role remains in the cluster account. Private IRSA issuer discovery uses current endpoint/resolver guidance. The guides distinguish management from data-event coverage, sample findings from threat detection, material rotation from credential rotation, and trust removal from issued-session containment. The existing EKS comparison URL remains the choice entry point.

Executed Python 3.13.17 baseline and ten mutation tests against synthetic trust/read fixtures. The checker enforces this lab's narrow review contract and rejects accidental broadening; it is not an IAM evaluator. A dedicated Linux CI workflow runs the same local checks. No AWS CLI version or account command was executed in this batch. Access Analyzer/simulation examples are source-reviewed instructions, not observed service results.

Remaining evidence: authorized IAM validation/simulation and actual allowed/denied requests; EKS role exchange and caller checks; Pod Identity target-role/cache migration; KMS/context and secret-consumer rotation failures; audit selectors/delivery and responder acknowledgement; session containment and independent recovery. Local mutation tests do not satisfy those acceptance requirements.

### AWS security validation

| Check | Recorded result |
| --- | --- |
| Repository checks | All fifteen required validator/test commands pass, including live GitHub label comparison. |
| Markdown and navigation | 425 files lint cleanly; relative targets, heading fragments, parent indexes, and reachability pass. |
| Catalog and retrieval definitions | 264 concepts; reproducible catalog; 72 retrieval definitions validate. |
| External URLs | All 537 checked unique linked/source URLs returned HTTP 200 after redirects; external fragments were not tested. Fenced command endpoints are not external citation links. |
| Retrieval execution | All thirteen new security questions retrieve the intended route among the top five chunks; a fresh absent token returns `NO_EVIDENCE`. This is lexical retrieval evidence, not model-answer quality. |
| Local examples | Baseline checker and ten mutation tests pass on Python 3.13.17, without credentials or network requests. |
| CI change | A dedicated workflow runs the fixture contracts and mutation tests on Python 3.13 in Linux. Hosted results must be inspected for the exact published commit. |

## Previous batch: FinOps and AWS FinOps

Reviewed both existing FinOps concepts and indexes, added eleven focused concepts plus two example indexes, and connected allocation, budgets/forecasts, anomalies, reporting/units, usage/rate optimization, Kubernetes costs, and AWS implementation routes. The four indexed FinOps directories have explicit learning and operational outcomes. All new concepts remain draft/unassigned.

FinOps Foundation, OpenCost, and AWS primary sources were reviewed on 2026-10-29. The guidance distinguishes delayed alerts from hard caps, resource tags from billing activation/backfill, recommendations from tested capacity changes, and modeled avoidance from realized financial results. The current Savings Plans type set and Data Exports options were checked rather than copied from older summaries.

The synthetic Python 3.13.17 lab passes thirteen tests: source/shared totals and credits reconcile, fractional cents use a declared boundary, rounding is deterministic, unknown ownership stays visible, invalid/mixed/duplicate data is rejected, zero units remain undefined, and quantity/rate effects are not double-counted. Its before/after demand example explicitly allows a rising total with an improved unit cost. All figures are teaching inputs, not customer data, price quotes, or observed savings.

AWS CLI 2.38.5 checked seven unique read-only examples offline: five output-skeleton validations and two input-parse-only checks. Budgets and anomaly subscriptions' generated outputs violated minimum-period/ARN constraints; no account-response or authentication result is inferred. Named profiles were omitted in offline checks. No AWS account call, export creation, notification, purchase, tag/backfill mutation, resource deletion, or workload optimization occurred.

Follow-ups require authorized notification delivery, real billing/report reconciliation, a representative controlled capacity/SLO test, actual commitment/financial interpretation, and attributable measured results. Kubernetes cost-tool deployment and provider-data adapters also need versioned environment evidence. The local CSV is deliberately not CUR/FOCUS data.

### FinOps validation

| Check | Recorded result |
| --- | --- |
| Repository checks | All fifteen required validator/test commands pass, including live GitHub label comparison. |
| Markdown and navigation | 414 files lint cleanly; links, heading fragments, parent indexes, and reachability pass. |
| Catalog and retrieval definitions | 255 concepts; reproducible catalog; 59 retrieval definitions validate. |
| External URLs | All 516 checked unique URLs returned HTTP 200 after redirects; external fragments were not tested. |
| Retrieval execution | All twelve new FinOps questions retrieve their expected route among the top five chunks; a fresh absent token returns `NO_EVIDENCE`. This is lexical retrieval evidence, not model-answer quality. |
| Local examples | The thirteen synthetic calculation tests pass with Python 3.13.17. Seven AWS CLI examples have the limited offline evidence described above; no account or production acceptance is inferred. |
| CI change | A dedicated workflow runs the synthetic tests and report on Python 3.13 in Linux. Hosted results must be inspected for the exact published commit. |

## Previous batch: Terraform

Reviewed all existing Terraform indexes and direct concepts, retained the workflow/state/fundamentals/local learning material, and added twelve focused concepts plus five code/lab indexes. The fourteen indexed Terraform directories now have explicit routes for language contracts, stable keys, modules, provider requirements/aliases, dependency locks, environment layout, workspaces, remote backends, diagnosis, review/CI, and practice. Reviewed means content/navigation/evidence assessment; the section is not uniformly runtime-verified production guidance.

Executed locally with Python 3.13.17 and Terraform 1.17.1 on Windows amd64. The Terraform archive SHA256 matched HashiCorp's published HTTPS list; its detached checksum signature was not verified. The provider lab installed hashicorp/local 2.9.1 with Terraform reporting HashiCorp signing; dependency checksum preparation included Windows amd64 and Linux amd64. Hosted CI runs the two new labs on Linux for each published revision; do not infer that result from local execution.

The module lab passes three Terraform contracts (one apply and two expected validation failures), rejects an invalid CLI plan with exit 1, observes changed/no-change outcomes 2/0, adds a stable key without replacing existing records, preserves two object IDs across address moves, separates default/preview state, and destroys both states' objects before deleting preview. The provider lab verifies its alias mapping, a local JSON artifact, locked installation, a no-change plan, destruction, and empty state. The original beginner lifecycle also passes init/validate/plan/apply/state/change/destroy with the new CLI baseline.

All new concepts remain draft/unassigned. Remote backend migration, competing writers, cloud IAM/provider behavior, provider-specific imports, real drift/recovery, hosted credentials, and artifact permission/approval checks remain explicit follow-ups. S3 backend snippets are source reviewed, not deployed; current documentation's opt-in S3 lock files and deprecated DynamoDB locking are distinguished from provider dependency locks.

### Terraform validation

| Check | Recorded result |
| --- | --- |
| Repository checks | All fifteen required validator/test commands pass, including live GitHub label comparison. |
| Markdown and navigation | 401 files lint cleanly; links, heading fragments, parent indexes, and reachability pass. |
| Catalog and retrieval definitions | 244 concepts; reproducible catalog; 47 retrieval definitions validate. |
| External URLs | All 490 checked unique URLs returned HTTP 200 after redirects; external fragments were not tested. |
| Retrieval execution | All eleven Terraform questions retrieve their expected route among the top five chunks; a fresh absent token returns `NO_EVIDENCE`. This is lexical retrieval evidence, not model-answer quality. |
| Local examples | Both new lab runners and the existing local state lifecycle pass with Terraform 1.17.1; provider installation, state/file cleanup, and no external resource creation are distinguished from remote acceptance. |
| CI change | The Terraform workflow pins 1.17.1, disables the CLI wrapper, and runs both local labs. Hosted results must be inspected for the exact published commit. |

## Previous batch: AWS networking

Scope: reviewed all three prior direct concepts (security groups, stateful networking, CloudFront), replaced the outline index with a learning path, and added seven focused concepts. The ten-guide section now covers address planning, effective routes, zonal/regional NAT, endpoints and private DNS, security boundaries, VPC/hybrid connectivity selection, a read-only lab, and symptom-driven diagnostics.

Official AWS sources reviewed on 2026-10-29. All ten concepts remain draft with unassigned ownership; no AWS account calls, infrastructure changes, or live packet/failover tests were performed. The section review is a content/navigation/evidence assessment, not a deployment attestation.

CLI evidence: v2.38.5 was executed locally. Twenty-six documented command occurrences reduce to sixteen unique commands. Fourteen EC2 commands passed offline output-skeleton validation. STS caller identity and CloudFront configuration passed input-skeleton parsing only: generated output placeholders failed ARN-length and origin-group-member constraints. Named profiles were omitted from offline tests; actual credentials/account authorization were not tested. This limitation is recorded in the lab and CloudFront guide.

Follow-ups: perform the read-only lab in an authorized account, record resolved DNS and actual path evidence, validate permitted/denied requests and planned failover, and add bounded Transit Gateway provisioning, hybrid DNS/BGP, and endpoint-policy lockout recovery procedures. No numeric cost estimate is asserted; current regional pricing and the actual traffic footprint are required for a deployment decision.

### AWS networking validation

| Check | Result |
| --- | --- |
| Repository profile and governance | All fifteen required validator/test commands passed, including the live GitHub label comparison. |
| Markdown and navigation | 384 files lint cleanly; local links, heading fragments, parent indexes, and reachability pass. |
| Catalog and retrieval cases | 232 concepts; reproducible catalog; 37 retrieval definitions validate. |
| External URLs | All 475 checked unique URLs returned HTTP 200 after redirects; external fragments were not tested. |
| Retrieval smoke checks | Eight targeted keyword queries retrieve their intended guide in the top five chunks; a fresh absent token returns `NO_EVIDENCE`. These are lexical smoke checks, not natural-language or model-answer quality evidence. |
| CLI / cloud | AWS CLI 2.38.5: fourteen output-skeleton checks and two parse-only checks as explained above; no cloud execution. |

A bounded correction in the linked CDN guide fixes the reversed cache-key explanation: missing representation-changing inputs risks mixed responses, while unnecessary inputs fragment cache. The edge section remains pending a full review.

## Previous batch: Kubernetes troubleshooting

Scope: the section index and all eleven direct guides. Four existing guides were expanded/refactored, seven focused guides added, and all direct routes connected. The symptom router now directs readers to DNS, Service routing, storage, scheduling, image pulls, rollouts, Gateway API/TLS, crashes, APISIX, or kind diagnostics.

Evidence: official Kubernetes, Gateway API, APISIX, and kind documentation reviewed on 2026-10-29. Each guide records its sources, expected observations, recovery boundaries, and return route. Source review is separate from runtime execution. All remain draft with an unassigned maintainer. Static validation results are recorded in the publication commit and CI.

Known follow-ups: reproduce these sequences in disposable clusters; record actual Kubernetes/controller versions and representative redacted outputs; exercise DNS/policy, topology/CSI, certificate, and rollback failures. No live Kubernetes, APISIX, kind, or storage-driver walkthrough was executed in this batch. The existing local regression lab is the practice route rather than another duplicate lab.

### Validation recorded for this batch

| Check | Result |
| --- | --- |
| Required repository checks | All fifteen validator/test commands passed, including live comparison of five GitHub labels. |
| Markdown and navigation | 377 files lint cleanly; relative targets, heading fragments, parent indexes, and reachability pass. |
| External URLs | All 446 checked unique URLs returned HTTP 200 after redirects; external fragments were not tested. |
| Catalog and retrieval cases | 225 concepts; reproducible catalog; all 29 retrieval-case definitions validate. Definition validation is not a measured natural-language retrieval score. |
| Local retrieval smoke check | Seven targeted keyword queries each retrieve their intended new guide in the top five chunks; a freshly generated absent token produces `NO_EVIDENCE`. No model generation was requested. |
| Runtime boundary | Python 3.13.17 and Node 24.22.1 ran local checks. Docker, kind, and Helm are unavailable; the installed kubectl executable is denied execution. Cluster behavior remains untested. |

The retrieval smoke check also exposed a tutorial issue: a hard-coded nonsense query matched its own indexed tutorial. The [RAG lab](../knowledge/llm/rag/repository-lab.md) now generates the absent query at runtime. This is a bounded correction; the RAG section has not received a full section review in this cycle.

Next review: when upstream behavior changes, a reader reports a failure, or runtime evidence becomes available. Weekly upkeep selects one useful improvement; it does not imply a full technical review of every page each week.

## Next sections and completion criteria

| Priority | Section / task | Completion criterion |
| --- | --- | --- |
| P2 | [AWS networking follow-up](../knowledge/cloud/aws/networking/index.md) | Execute the authorized read-only lab and controlled traffic/failover drills; expand transit/hybrid deployment and endpoint-policy recovery procedures. |
| P2 | [Terraform follow-ups](../knowledge/terraform/index.md) | Execute bounded remote lock/migration/restore, provider import/drift, and hosted credential/artifact drills; preserve the local lab contracts and cleanup evidence. |
| P2 | [FinOps follow-ups](../knowledge/finops/index.md) | Validate real notification/billing/workload outcomes and data adapters; preserve synthetic calculations as a separate evidence level. |
| P2 | [AWS security follow-ups](../knowledge/cloud/aws/security/index.md) | Execute the live IAM/identity, data protection, audit/delivery, and session-response acceptance listed in the current review; retain the synthetic contract boundary. |
| P2 | [Core reader follow-ups](../knowledge/start-here.md) | Run independent beginner/platform sessions, preserve the local acceptance gates, and validate one authorized cloud handoff. |
| P2 | [AWS governance follow-ups](../knowledge/cloud/aws/governance-and-access/index.md) | Validate real human/account collection and authorization, guardrails/provisioning, independent emergency access and session containment; preserve the synthetic-only evidence boundary. |
| P2 | [Manifest extensions](../knowledge/kubernetes/applications-and-tools/manifest-validation/index.md) | Preserve the recorded offline/live checks. Add Helm release, GitOps controller and CRD admission scenarios. |
| P2 | [Istio runtime extensions](../knowledge/kubernetes/applications-and-tools/istio/index.md) | Preserve the recorded sidecar identity/JWT/mTLS matrix. Add ambient waypoint and staged rollout cases. |
| P2 | [Collector extensions](../knowledge/kubernetes/observability/collector-lab.md#evidence-and-limits) | Preserve the recorded twelve-check trace run; add persistent-queue replay, overflow and metrics/logs scenarios. |
| P2 | [Kafka aggregation extensions](../knowledge/cross-topic-guides/kubernetes-data-aggregation.md#evidence-and-limits) | Preserve the eleven-check run; add multi-broker/node-loss, state ownership/rebalancing, poison-record quarantine, backups and migrations. |
| P2 | [CDK follow-ups](../knowledge/cloud/aws/cdk/typescript-and-python-labs.md) | Preserve paired template/mutation checks; add a hashed Python transitive lock and an SDK upgrade comparison. AWS authorization/deletion/replacement remain separate account-backed evidence. |
| P2 | [New learning series](../knowledge/index.md#expanded-learning-paths) | Recheck version-sensitive security/availability claims and add actual disposable-environment evidence when available. |

## Indexed-section inventory

The table is an on-disk snapshot of every knowledge directory index. Direct counts exclude reserved `index.md` and `log.md`. Pending means not reviewed in this quality cycle, not that the section is empty or defective. A parent stays pending when only one child is reviewed. Reconcile this inventory whenever directories are added or removed.

| Section | Direct concepts | Review state |
| --- | --- | --- |
| [ai/ai-tooling](../knowledge/ai/ai-tooling/index.md) | 3 | Pending |
| [ai/ai-tooling/knowledge-bases/examples](../examples/ai/ai-tooling/knowledge-bases/README.md) | 0 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2/concepts](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/concepts/index.md) | 3 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/index.md) | 1 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2/references/attesters](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/references/attesters/index.md) | 1 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2/references/executors](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/references/executors/index.md) | 1 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2/references](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/references/index.md) | 0 | Pending |
| [ai/ai-tooling/knowledge-bases/examples/okf-v0.2/references/sources](../examples/ai/ai-tooling/knowledge-bases/okf-v0.2/references/sources/index.md) | 4 | Pending |
| [ai/ai-tooling/knowledge-bases](../knowledge/ai/ai-tooling/knowledge-bases/index.md) | 7 | Pending |
| [ai](../knowledge/ai/index.md) | 0 | Pending |
| [cloud/aws/architecture](../knowledge/cloud/aws/architecture/index.md) | 3 | Pending |
| [cloud/aws/cdk/examples](../examples/cloud/aws/cdk/README.md) | 0 | Regression driver added; execution recorded above |
| [cloud/aws/cdk/examples/python](../examples/cloud/aws/cdk/python/README.md) | 0 | Shared contract and mutation adapter reviewed |
| [cloud/aws/cdk/examples/typescript](../examples/cloud/aws/cdk/typescript/README.md) | 0 | Contract, mutation adapter and identity demonstration locally executed |
| [cloud/aws/cdk](../knowledge/cloud/aws/cdk/index.md) | 5 | All five concepts source-reviewed; local synthesis/identity evidence; AWS lifecycle evidence open |
| [cloud/aws/compute](../knowledge/cloud/aws/compute/index.md) | 4 | Pending |
| [cloud/aws/databases](../knowledge/cloud/aws/databases/index.md) | 3 | Pending |
| [cloud/aws/finops](../knowledge/cloud/aws/finops/index.md) | 5 | Reviewed 2026-10-29; real billing/workload evidence open |
| [cloud/aws/fundamentals](../knowledge/cloud/aws/fundamentals/index.md) | 0 | Pending |
| [cloud/aws/governance-and-access](../knowledge/cloud/aws/governance-and-access/index.md) | 10 | Reviewed 2026-11-10; live account evidence open |
| [cloud/aws/governance-and-access/examples](../examples/cloud/aws/governance-and-access/README.md) | 0 | Reviewed 2026-11-10; synthetic local evidence |
| [cloud/aws/governance-and-access/examples/access-review-lab](../examples/cloud/aws/governance-and-access/access-review-lab/README.md) | 1 | Reviewed 2026-11-10; synthetic local evidence |
| [cloud/aws](../knowledge/cloud/aws/index.md) | 0 | Pending |
| [cloud/aws/networking](../knowledge/cloud/aws/networking/index.md) | 10 | Reviewed 2026-10-29; runtime and advanced procedures open |
| [cloud/aws/security](../knowledge/cloud/aws/security/index.md) | 12 | Reviewed 2026-11-10; live evidence open |
| [cloud/aws/security/examples](../examples/cloud/aws/security/README.md) | 0 | Reviewed 2026-11-10; live evidence open |
| [cloud/aws/security/examples/policy-contract-lab](../examples/cloud/aws/security/policy-contract-lab/README.md) | 1 | Reviewed 2026-11-10; live evidence open |
| [cloud/aws/storage](../knowledge/cloud/aws/storage/index.md) | 0 | Pending |
| [cloud/aws/troubleshooting](../knowledge/cloud/aws/troubleshooting/index.md) | 0 | Pending |
| [cloud/edge](../knowledge/cloud/edge/index.md) | 4 | Pending |
| [cloud/gcloud](../knowledge/cloud/gcloud/index.md) | 1 | Pending |
| [cloud](../knowledge/cloud/index.md) | 0 | Pending |
| [cloud/solutions](../knowledge/cloud/solutions/index.md) | 1 | Pending |
| [cross-topic-guides/examples/data-aggregation](../examples/cross-topic-guides/data-aggregation/README.md) | 0 | Pending |
| [cross-topic-guides/examples](../examples/cross-topic-guides/README.md) | 0 | Pending |
| [cross-topic-guides](../knowledge/cross-topic-guides/index.md) | 19 | Partial: beginner route reviewed 2026-11-10; other concepts pending |
| [databases](../knowledge/databases/index.md) | 2 | Pending |
| [databases/kafka](../knowledge/databases/kafka/index.md) | 5 | Pending |
| [databases/mongodb](../knowledge/databases/mongodb/index.md) | 5 | Pending |
| [decision-records](../knowledge/decision-records/index.md) | 5 | Pending |
| [devops/code-quality](../knowledge/devops/code-quality/index.md) | 2 | Pending |
| [devops/development-environments/examples](../examples/devops/development-environments/README.md) | 0 | Pending |
| [devops/development-environments/examples/local/.devcontainer](../examples/devops/development-environments/local/.devcontainer/README.md) | 0 | Pending |
| [devops/development-environments/examples/local](../examples/devops/development-environments/local/README.md) | 0 | Pending |
| [devops/development-environments](../knowledge/devops/development-environments/index.md) | 5 | Pending |
| [devops](../knowledge/devops/index.md) | 0 | Pending |
| [finops/examples/cost-analysis-lab](../examples/finops/cost-analysis-lab/README.md) | 1 | Reviewed 2026-10-29; real billing/workload evidence open |
| [finops/examples](../examples/finops/README.md) | 0 | Reviewed 2026-10-29; real billing/workload evidence open |
| [finops](../knowledge/finops/index.md) | 7 | Reviewed 2026-10-29; real billing/workload evidence open |
| [git/best-practices](../knowledge/git/best-practices/index.md) | 0 | Pending |
| [git/commands](../knowledge/git/commands/index.md) | 6 | Pending |
| [git/github-actions](../knowledge/git/github-actions/index.md) | 9 | Pending |
| [git](../knowledge/git/index.md) | 0 | Pending |
| [git/tricks](../knowledge/git/tricks/index.md) | 0 | Pending |
| [git/troubleshooting](../knowledge/git/troubleshooting/index.md) | 1 | Pending |
| [knowledge bundle](../knowledge/index.md) | 2 | Pending |
| [kubernetes/applications-and-tools](../knowledge/kubernetes/applications-and-tools/index.md) | 15 | Pending |
| [kubernetes/applications-and-tools/istio/examples](../examples/kubernetes/applications-and-tools/istio/README.md) | 0 | Reviewed 2026-11-16 with hosted sidecar results |
| [kubernetes/applications-and-tools/istio](../knowledge/kubernetes/applications-and-tools/istio/index.md) | 6 | Partial review 2026-11-16. Lab executed. Other chapters pending. |
| [kubernetes/applications-and-tools/kro/examples](../examples/kubernetes/applications-and-tools/kro/README.md) | 0 | Reviewed 2026-11-23 with hosted lifecycle evidence |
| [kubernetes/applications-and-tools/kro](../knowledge/kubernetes/applications-and-tools/kro/index.md) | 5 | Partial 2026-11-23. Lab executed. Other four concepts pending. |
| [kubernetes/applications-and-tools/manifest-validation/examples](../examples/kubernetes/applications-and-tools/manifest-validation/README.md) | 0 | Reviewed 2026-11-10; pinned hosted lab passes, Helm/GitOps/CRD extensions open |
| [kubernetes/applications-and-tools/manifest-validation/examples/policy](../examples/kubernetes/applications-and-tools/manifest-validation/policy/README.md) | 0 | Reviewed 2026-11-10; pinned hosted lab passes, Helm/GitOps/CRD extensions open |
| [kubernetes/applications-and-tools/manifest-validation](../knowledge/kubernetes/applications-and-tools/manifest-validation/index.md) | 5 | Reviewed 2026-11-10; pinned hosted lab passes, Helm/GitOps/CRD extensions open |
| [kubernetes/applications-and-tools/platform-tooling](../knowledge/kubernetes/applications-and-tools/platform-tooling/index.md) | 14 | Secret delivery, Vault/GitOps encryption and cert-manager source-reviewed; nineteen synthetic ESO runtime and 21 local encryption checks; certificate schema/help checks only; other concepts and provider/controller evidence open |
| [kubernetes/best-practices](../knowledge/kubernetes/best-practices/index.md) | 0 | Pending |
| [kubernetes/commands](../knowledge/kubernetes/commands/index.md) | 6 | Pending |
| [kubernetes/core-objects](../knowledge/kubernetes/core-objects/index.md) | 2 | Pending |
| [kubernetes/crossplane](../knowledge/kubernetes/crossplane/index.md) | 17 | Pending |
| [kubernetes/examples](../examples/kubernetes/README.md) | 0 | Pending |
| [kubernetes/examples/local-deployment-learning-path](../examples/kubernetes/local-deployment-learning-path/README.md) | 0 | Reviewed 2026-11-10; hosted runtime per revision, platform repetition open |
| [kubernetes/fundamentals](../knowledge/kubernetes/fundamentals/index.md) | 1 | Reviewed 2026-11-10; independent reader evidence open |
| [kubernetes](../knowledge/kubernetes/index.md) | 0 | Pending |
| [kubernetes/observability/examples](../examples/kubernetes/observability/README.md) | 0 | Pending |
| [kubernetes/observability](../knowledge/kubernetes/observability/index.md) | 7 | Partial: Collector lab reviewed and executed; six concepts pending |
| [kubernetes/tricks](../knowledge/kubernetes/tricks/index.md) | 0 | Pending |
| [kubernetes/troubleshooting](../knowledge/kubernetes/troubleshooting/index.md) | 11 | Reviewed 2026-10-29; runtime follow-ups open |
| [llm](../knowledge/llm/index.md) | 0 | Pending |
| [llm/rag/examples](../examples/llm/rag/README.md) | 0 | Pending |
| [llm/rag](../knowledge/llm/rag/index.md) | 6 | Pending |
| [migrations](../knowledge/migrations/index.md) | 0 | Pending |
| [migrations/velero](../knowledge/migrations/velero/index.md) | 9 | Pending |
| [programming-languages](../knowledge/programming-languages/index.md) | 1 | Pending |
| [security/identity-federation](../knowledge/security/identity-federation/index.md) | 3 | Pending |
| [security](../knowledge/security/index.md) | 0 | Pending |
| [solutions-architect](../knowledge/solutions-architect/index.md) | 1 | Pending |
| [templates](../knowledge/templates/index.md) | 5 | Pending |
| [terraform/best-practices](../knowledge/terraform/best-practices/index.md) | 1 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/commands](../knowledge/terraform/commands/index.md) | 2 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples](../examples/terraform/README.md) | 0 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples/local-state-lifecycle](../examples/terraform/local-state-lifecycle/README.md) | 1 | Rechecked 2026-11-10; local runner, remote/cloud procedures open |
| [terraform/examples/module-workspace-lab/child](../examples/terraform/module-workspace-lab/child/README.md) | 0 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples/module-workspace-lab](../examples/terraform/module-workspace-lab/README.md) | 1 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples/module-workspace-lab/tests](../examples/terraform/module-workspace-lab/tests/README.md) | 0 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples/provider-alias-lab/child](../examples/terraform/provider-alias-lab/child/README.md) | 0 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/examples/provider-alias-lab](../examples/terraform/provider-alias-lab/README.md) | 1 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/fundamentals](../knowledge/terraform/fundamentals/index.md) | 5 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform](../knowledge/terraform/index.md) | 0 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/language](../knowledge/terraform/language/index.md) | 2 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/project-structure](../knowledge/terraform/project-structure/index.md) | 2 | Reviewed 2026-10-29; remote/cloud procedures open |
| [terraform/troubleshooting](../knowledge/terraform/troubleshooting/index.md) | 1 | Reviewed 2026-10-29; remote/cloud procedures open |

## Related planning

- [Quality standard and original checklist](archive/knowledge-content-quality-expansion-plan.md)
- [Maintenance review queue](maintenance-review-queue.md)
- [Prioritized roadmap](../ROADMAP.md)
- [Back to repository](../README.md)
