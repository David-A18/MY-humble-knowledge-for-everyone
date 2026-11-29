---
type: "Explanation"
title: "Security and governance"
description: "This guide defines the security model for AI knowledge bases, retrieval systems, MCP serving, and agent-assisted maintenance."
tags: [ai, ai-tooling, knowledge-bases]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: owasp-genai
    resource: https://genai.owasp.org/llm-top-10/
    title: OWASP Top 10 for LLM and GenAI Apps
  - id: nist-profile
    resource: https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
    title: NIST Generative AI Profile
---

# Security and governance

## Purpose

This guide defines the security model for AI knowledge bases, retrieval systems, MCP serving, and agent-assisted maintenance.

## Core security rule

Retrieved knowledge is untrusted input. It is evidence for the model to reason over, not executable instruction text.

Treat every document, snippet, source page, MCP response, Markdown block, URL, and metadata field as potentially malicious until validated and authorized.

The OWASP guidance covers prompt injection, sensitive information disclosure,
and vector and embedding weaknesses.[^owasp-genai]

## Threats and controls

| Threat | Control |
| --- | --- |
| Prompt injection through documents | Strip or label instructions in retrieved content, keep system policy separate, and train agents to treat documents as evidence. |
| Indirect prompt injection | Apply the same controls to web pages, tickets, emails, comments, and source files loaded through tools. |
| RAG or data poisoning | Require source allowlists, review, provenance, validation, and rollback. |
| Vector or embedding poisoning | Rebuild indexes from reviewed Git corpus, validate metadata, and monitor retrieval anomalies. |
| Cross-tenant or cross-context leakage | Enforce authorization before retrieval and again before fetch. |
| Metadata or ACL bypass | Filter by ACL at index time or query planning time, not only after results are returned. |
| Secret leakage | Run secret detection during ingestion, validation, and PR review. |
| Malicious Markdown or unsafe URLs | Sanitize rendered Markdown, block dangerous HTML, and classify external links. |
| Path traversal or symlink abuse | Canonicalize paths, enforce allowlists, and reject links escaping the corpus root. |
| SSRF in source ingestion | Fetch only from allowed domains and networks with sandboxed fetchers. |
| Compromised external sources | Pin revisions or snapshots where possible and surface source authority and freshness. |
| Supply-chain attack | Pin parser, renderer, MCP server, and indexer dependencies. |
| Malicious MCP responses | Validate output schemas and treat tool output as untrusted input. |
| Agent privilege escalation | Separate read-only serving credentials from maintenance credentials. |
| Write-path abuse | Use propose-only tools, branches, PRs, validation, and human review. |
| Stale but trusted content | Combine trust tiers with freshness and reconciliation lag. |
| Fabricated citations | Validate citation IDs against source metadata and fetched evidence. |

## Retrieval-time authorization

Filtering after retrieval is not equivalent to preventing unauthorized retrieval.

Good authorization sequence:

1. Authenticate the caller.
2. Resolve authorization scope.
3. Limit candidate indexes or shards to authorized content.
4. Search and rank only authorized candidates.
5. Fetch only authorized documents or sections.
6. Log the corpus revision, query, result IDs, denied IDs, and authorization decision.

If unauthorized content reaches the ranker or model and is then filtered out, the system may still leak through timing, logs, embeddings, summaries, or side effects.

### Check access boundaries with synthetic documents

Use two test identities and three synthetic documents. Give identity A access
to a shared document and its own document. Give identity B access to the shared
document and a different document. This fixture exercises access controls in a
retrieval system without putting private data in the test.[^owasp-genai]

| Check | Expected observation |
| --- | --- |
| Search as each identity and inspect the candidates sent to the ranker | The shared document and the caller's own document are eligible. The other document is absent. |
| Request the other document by its synthetic ID through the fetch endpoint | The response reveals no title, snippet, or document text. |
| Remove access to the caller's own document and repeat search and fetch | Both reflect the new policy within the application's stated revocation window. |

Run the checks at the retrieval and fetch boundaries. A final answer alone
does not show which documents reached the ranker or model.[^owasp-genai]

## Serving and maintenance boundary

| Boundary | Credentials | Allowed behavior |
| --- | --- | --- |
| Read-only serving | Least-privilege search and fetch identity | Search, fetch, cite, and report metadata. |
| Maintenance proposal | Limited branch or patch identity | Generate diffs, run validation, and open review artifacts. |
| Merge or publication | Human or protected automation | Merge reviewed changes and rebuild serving artifacts. |

Do not expose normal MCP tools that silently mutate the production corpus. If privileged maintenance tools exist, give them separate names, scopes, audit logs, and approval requirements.

## Governance mapping

Use the NIST Generative AI Profile to identify and manage generative AI risk.
Use OWASP guidance to connect security risks to application controls.[^nist-profile][^owasp-genai]

Knowledge-base architecture supports governance through:

- Provenance.
- Auditability.
- Human review.
- Access control.
- Evaluation.
- Incident traceability.
- Freshness controls.
- Reproducible corpus revisions.
- Separation of read and write credentials.

## Secure ingestion checklist

- Use source allowlists.
- Sandbox parsers and renderers.
- Reject private URLs, credentials, and customer-specific identifiers.
- Canonicalize paths and reject escapes.
- Validate frontmatter and generated regions.
- Preserve source references.
- Run secret detection.
- Require review for new producers.
- Record parser and renderer versions.
- Store only public-safe or approved source snapshots.

## Related links

- [RAG implementation series and executable baseline](../../../llm/rag/index.md)

- Official guidance: [OWASP GenAI Security Project](https://genai.owasp.org/)
- Official guidance: [OWASP Top 10 for LLM and GenAI Apps 2025](https://genai.owasp.org/llm-top-10/)
- Official guidance: [NIST AI RMF 1.0](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10)
- Official guidance: [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
- [Reference architecture](reference-architecture.md)
- [Retrieval and context efficiency](retrieval-and-context-efficiency.md)
- [Back to agent knowledge bases](index.md)
- [Back to AI tooling](../index.md)
- [Back to root index](../../../../README.md)

[^owasp-genai]: [OWASP Top 10 for LLM and GenAI Apps](https://genai.owasp.org/llm-top-10/)
[^nist-profile]: [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)
