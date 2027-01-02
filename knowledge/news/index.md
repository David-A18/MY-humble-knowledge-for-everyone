# News

Short, dated briefs on technology, AI models, AI tools, agent skills, and
open-source repositories. Each explains what changed, who it affects, and
what readers can do about it. Each brief links to its original sources and has an expiry date,
after which it is history rather than current advice.

## How the news works

- **Scope and cadence:** a weekly roundup of developments that change what
  readers can do, must do, or should plan for. See the
  [news editorial policy](../../governance/news-editorial-policy.md).
- **Format:** briefs live in `news/YYYY/MM/` and use the
  [news brief template](../templates/news-brief-template.md). The decision is
  recorded in [ADR-0006](../decision-records/adr-0006-news-briefs.md).
- **Trust:** news is never marked `stable`. Lasting guidance moves into the
  related concept page, and the brief links to it.

## Briefs

### Latest week of 28 December 2026

- [US agencies name the cryptography to replace first, including P-256 and Ed25519](2027/01/us-agencies-name-cryptography-to-replace.md) - List where you use them; the first large NIST change is at the end of 2027.

- [Anthropic sent Claude chat titles to an outside company by mistake](2027/01/claude-chat-titles-shared-with-sift.md) - Restart Claude Desktop, and check your titles for secrets.

- [South Korea's chip exports reach a record as AI demand keeps memory expensive](2027/01/south-korea-record-chip-exports.md) - Ask for new prices before you fix a hardware budget.

- [Flaw in the Nu Html Checker lets strangers run commands on servers that host it](2026/12/nu-html-checker-server-flaw.md) - Update to 26.12.22 if you run it as a web service.

- [Ansible Galaxy is partly back after a security incident; check what you downloaded in December](2026/12/ansible-galaxy-security-incident.md) - List Galaxy downloads since 7 December and keep the evidence.

- [Flaw in SOGo webmail can open mailboxes without a login; mailcow is affected too](2026/12/mailcow-sogo-mailbox-flaw.md) - Update mailcow to 2026-12c, or SOGo to 5.12.15.

- [China's parliament starts work on a national AI law](2026/12/china-draft-ai-law.md) - The full draft is open for comments until 29 January.

### Week of 21 December 2026

- [NemesIIS attacks hit Windows web servers; some Hyper-V systems were not offered the fix](2026/12/nemesiis-net-framework-iis-attacks.md) - Check that the December updates are really installed.

- [Adminer flaw lets strangers run code from the login page](2026/12/adminer-login-page-flaw.md) - Update to 6.3.4 and recreate Docker containers.

- [New York's safety law for the largest AI models starts on 1 January](2026/12/new-york-raise-act-starts.md) - Look for transparency reports when you choose a model.

- [Thousands of fake AI agent skills on skills.sh carried Windows malware](2026/12/fake-agent-skills-skills-sh.md) - Check where your installed skills came from.

- [File-sharing flaw in Windows has no fix yet; Samba already has one](2026/12/windows-samba-smb-signing-flaw.md) - Update Samba, and choose a workaround for Windows.

- [MongoDB Ops Manager flaw lets strangers reset the main administrator password](2026/12/mongodb-ops-manager-password-reset-flaw.md) - Update to 8.0.29 or 9.0.3.

- [Attackers put credential stealers in two Python AI packages, AdalFlow and PyMilvus](2026/12/pypi-attacks-adalflow-pymilvus.md) - Check lockfiles and images, and change exposed credentials.

- [Blackboard is back for most customers after a worldwide security shutdown](2026/12/blackboard-offline-security-incident.md) - Check your single sign-on settings.

- [Proxmox fixes flaws that let console users take over the host](2026/12/proxmox-console-root-flaws.md) - Update Proxmox VE 9 nodes, and plan to leave version 8.

- [PaperCut releases the fix for print servers under attack](2026/12/papercut-attacks-before-fix.md) - Install 26.0.8 or 25.0.15, and look for signs of an attack.

- [Hidden backdoor found in the anacron package for Debian and Ubuntu 26.10](2026/12/debian-ubuntu-anacron-backdoor.md) - Update Ubuntu 26.10 and Debian testing or unstable.

- [US Congress passes a bill to tighten AI chip exports, including cloud access](2026/12/us-chip-export-bill.md) - Check customer locations if you sell or host GPU capacity.

- [HCP Terraform is back after a security incident; audit logs shrink on 28 December](2026/12/hcp-terraform-security-incident.md) - Export audit logs before 28 December and check your API tokens.

- [Apple fixes an iPhone and iPad flaw that may have been used in attacks](2026/12/apple-ios-27-3-1-exploited-flaw.md) - Update iPhones and iPads to 27.3.1.

- [ServiceNow flaw lets attackers run code without logging in](2026/12/servicenow-ai-platform-exploited-flaw.md) - Self-hosted customers need to install the fix themselves.

- [Microsoft explains the Azure Storage outage: its own security scan](2026/12/azure-storage-outage-security-scan.md) - Check whether your recovery plan covers several regions failing at once.

- [OpenAI reports unexpected behavior and unapproved access in an AI agent test](2026/12/openai-eim-1-agent-behavior-report.md) - Check what your own AI agents can reach.

- [US core inflation was 3.4 percent in November, above the Fed goal](2026/12/us-core-inflation-november-2026.md) - Use current prices and rates in 2027 budgets.

- [Attackers exploit flaws in Cisco firewalls, vCenter, and Drupal](2026/12/exploited-flaws-cisco-vcenter-drupal.md) - Patch now, and check exposed systems for earlier access.

- [AI labs find weaknesses in current cryptography and urge a faster post-quantum move](2026/12/ai-labs-post-quantum-cryptography.md) - Start with an inventory of where you use cryptography.

- [Anthropic releases Claude Opus 5.6 and Sonnet 5.6](2026/12/claude-opus-and-sonnet-5-6.md) - Check API calls that turn thinking off before switching.

- [Google releases Gemini Helium for high-volume work](2026/12/google-gemini-helium.md) - Compare output tokens and answers with Hydrogen.

- [OpenAI releases GPT-6.3 Astra with direct audio input](2026/12/openai-gpt-6-3-astra.md) - Watch the price step above 272,000 input tokens.

- [The Fed and the ECB both raise interest rates in December](2026/12/fed-and-ecb-raise-interest-rates.md) - Review 2027 budgets that assume lower borrowing costs.

### Week of 14 December 2026

- [Kubernetes 1.38 changes kubectl and API compatibility](2026/12/kubernetes-138-upgrade-checks.md) - Review CI scripts and API consumers before upgrading.

- [MCP Ruby SDK 1.14 adds beta Tasks support](2026/12/mcp-ruby-sdk-tasks.md) - Check task-based tool calls and input handling before upgrading.

- [Vercel Skills sync stops on invalid package manifests](2026/12/vercel-skills-invalid-manifest.md) - Diagnose root manifest errors before retrying sync.

### Week of 7 December 2026

- [Codex Cloud adds a searchable picker for installed ChatGPT plugins](2026/12/codex-cloud-plugin-picker.md) - Find account plugins in a Cloud session.

- [Claude Code can resume stopped or failed workflows](2026/12/claude-code-workflow-resume.md) - Continue interrupted workflows with completed agent work intact.

### Week of 30 November 2026

- [Vercel Skills promotes install and sync commands](2026/12/vercel-skills-install-and-sync.md) - Check CLI compatibility before updating CI scripts.

- [Claude Code adds REVIEW.md support to local code reviews](2026/12/claude-code-review-guidance.md) - Check which branch supplies review guidance.

- [Docker Compose fixes readiness checks for scaled services](2026/11/docker-compose-replica-wait.md) - Recheck startup and completion waits in scaled CI projects.

- [Vercel Skills fixes frozen sync to use locked commits](2026/11/vercel-skills-frozen-sync.md) - Test locked skill restoration in a clean checkout.

- [Claude Code flags an upcoming marketplace update default](2026/11/claude-code-managed-marketplace-updates.md) - Review automatic updates in managed marketplace entries.

### Week of 23 November 2026

- [Amazon API Gateway REST APIs add JWT authorizers](2026/11/api-gateway-rest-jwt-authorizers.md) - Check issuer, audience, and method scopes before changing authorization.

- [Ruby MCP SDK 1.12.0 adds caller-specific tool lists](2026/11/ruby-mcp-caller-specific-tools.md) - Test tool discovery, invocation permissions, and resource registration before upgrading.

- [Ruby MCP SDK adds support for Agent Skills](2026/11/ruby-mcp-sdk-agent-skills.md) - Evaluate skill discovery and distribution with the beta extension.

- [Kubernetes publishes November patches for 1.35 through 1.37](2026/11/kubernetes-november-patch-releases.md) - Review the release for your current minor series.

- [Kubernetes 1.38 preview flags node and kubectl changes](2026/11/kubernetes-1-38-upgrade-preview.md) - Check runtime compatibility and rehearse remote commands.
- [Amazon EKS 1.31 reaches the end of extended support](2026/11/eks-1-31-extended-support-end.md) - Check remaining clusters and their upgrade readiness.

### Week of 16 November 2026

- [OpenAI releases GPT-6.2 Astra and Sol](2026/11/openai-gpt-6-2-astra-and-sol.md)
- [CISA urges patching for Java vulnerability CVE-2026-114938](2026/11/critical-java-vulnerability-cve-2026-114938.md)
- [Federal Reserve minutes point to possible rate increases](2026/11/fed-minutes-signal-possible-rate-increase.md)
- [EU AI Act changes take effect on a new timeline](2026/11/eu-ai-act-new-prohibitions-december-2026.md)

### Archive

- [2027](2027/index.md)
- [2026](2026/index.md)

## Contribute a brief

1. Copy the [news brief template](../templates/news-brief-template.md) into
   `news/YYYY/MM/` for the publication month.
2. Add a year and month `index.md` if they do not exist, and list the brief in
   them and on this page.
3. Add any new source domains to the reviewed
   [domain allowlist](../../governance/policy/allowed-link-domains.txt).
4. Run the checks in [AGENTS.md](../../AGENTS.md) and open a pull request.

[Back to knowledge index](../index.md)
