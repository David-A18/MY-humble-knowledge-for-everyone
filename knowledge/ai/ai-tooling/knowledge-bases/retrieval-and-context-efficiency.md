---
type: "Explanation"
title: "Retrieval and context efficiency"
description: "This guide explains how to design retrieval for agent knowledge bases as a measurable context budget rather than a race to return more text."
tags: [ai, ai-tooling, knowledge-bases]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: sentence-transformers-retrieve-rerank
    title: Sentence Transformers retrieve and rerank guide
    resource: https://github.com/huggingface/sentence-transformers/blob/main/examples/sentence_transformer/applications/retrieve_rerank/README.md
  - id: elastic-synonym-graph
    title: Elasticsearch synonym graph token filter
    resource: https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter
  - id: elastic-analyze
    title: Elasticsearch Analyze API
    resource: https://www.elastic.co/docs/api/elasticsearch/operation/operation-indices-analyze
  - id: elastic-match-query
    title: Elasticsearch match query
    resource: https://www.elastic.co/docs/reference/query-languages/query-dsl/query-dsl-match-query
---

# Retrieval and context efficiency

## Purpose

This guide explains how to design retrieval for agent knowledge bases as a measurable context budget rather than a race to return more text.

## Retrieval principle

Retrieval should minimize:

- Context tokens.
- Bytes returned.
- Irrelevant documents.
- Model calls.
- Retrieval latency.
- Repeated source loading.

Returning more information than required is an efficiency defect when a smaller, more authoritative result would answer the question.

## Progressive disclosure

| Level | Returned content | Use |
| --- | --- | --- |
| 1 | Navigation and index metadata | Let the agent choose the right area without loading articles. |
| 2 | Search results with titles, IDs, snippets, summaries, authority, trust, freshness, and tags | Let the agent pick candidate concepts. |
| 3 | Specific document or section | Provide enough evidence to answer. |
| 4 | Related evidence, source snapshots, or full source | Use only for high-stakes answers, conflicts, or verification. |

The serving layer should make each level explicit. A search call should not return whole documents by default.

## Lexical-first retrieval

Start with a lexical baseline and include questions with exact flags, product
names, error messages, and paraphrases. Sentence Transformers documents a
two-stage pipeline in which lexical or embedding search produces candidates
and a CrossEncoder scores each query-candidate pair.[^sentence-transformers-retrieve-rerank]

Record the candidates and the final ranked results for each reference question.
Use the stage where expected evidence disappears to choose the next experiment.[^sentence-transformers-retrieve-rerank]

| Observation | Next check |
| --- | --- |
| The expected evidence never enters the candidate list. | Inspect indexing, filters, aliases, and query terms. For repeated paraphrase misses, compare embedding retrieval with the lexical baseline. |
| The expected evidence is a candidate but falls below the final cutoff. | Inspect the rank order and compare reranking on the same candidate set. |
| The evidence reaches the final results but the answer omits it. | Check which sections actually reach the model and review the answer separately. |

For example, if the query "identity federation" misses a page indexed as
"OIDC trust," test a synonym or embedding-based candidate search. If the
page already appears at rank 8 and the model receives only the top 3 results,
test whether reranking moves it into the supplied context. Compare candidate
recall, final evidence recall, and retrieval latency on the same reference
questions.[^sentence-transformers-retrieve-rerank]

### Test a search-time synonym

For an Elasticsearch lexical baseline, use `synonym_graph` in a search
analyzer when readers use a well-defined abbreviation or a multi-word
equivalent. For example, test a rule for `rbac, role based access control`
with the same tokenizer and filters you use for queries.[^elastic-synonym-graph]

First, check how the analyzer expands the abbreviation. Send this request
to a test Elasticsearch instance. It uses an inline analyzer and leaves
index settings untouched.[^elastic-analyze][^elastic-synonym-graph]

```http
POST /_analyze
{
  "tokenizer": "standard",
  "filter": [
    "lowercase",
    {
      "type": "synonym_graph",
      "expand": true,
      "synonyms": ["rbac, role based access control"]
    }
  ],
  "text": "RBAC"
}
```

Expect the result to contain `rbac` and the terms `role`, `based`, `access`,
and `control`. Repeat with `role based access control` and look for the
`rbac` token to verify expansion in the other direction. Then repeat with
`attribute based access control` and check that no `rbac` token appears. This checks analysis. Document relevance
still needs the retrieval comparison below.[^elastic-analyze][^elastic-synonym-graph]

I ran the request against an isolated Elasticsearch 9.6.0 instance. Both
equivalent inputs returned `rbac`, `role`, `based`, `access`, and `control`.
The control input returned `attribute`, `based`, `access`, and `control`.
The run checked token output only.

### Compare document matches

On a disposable Elasticsearch instance, create an index with one field
that uses standard analysis. Define a second analyzer for query time so
both searches use the same indexed documents.[^elastic-match-query][^elastic-synonym-graph]

```http
PUT /kb-synonym-demo
{
  "settings": {
    "analysis": {
      "filter": {
        "kb_synonyms": {
          "type": "synonym_graph",
          "expand": true,
          "synonyms": ["rbac, role based access control"]
        }
      },
      "analyzer": {
        "kb_query": {
          "tokenizer": "standard",
          "filter": ["lowercase", "kb_synonyms"]
        }
      }
    }
  },
  "mappings": {
    "properties": {
      "title": {"type": "text", "analyzer": "standard"}
    }
  }
}

PUT /kb-synonym-demo/_doc/rbac?refresh=true
{"title": "Role based access control"}

PUT /kb-synonym-demo/_doc/abac?refresh=true
{"title": "Attribute based access control"}

POST /kb-synonym-demo/_search
{
  "query": {
    "match": {
      "title": {"query": "RBAC", "analyzer": "kb_query", "operator": "and"}
    }
  }
}
```

Repeat the search with the analyzer and query values below. Check the
document IDs in `hits.hits`.[^elastic-match-query]

| Analyzer | Query | Expected document IDs |
| --- | --- | --- |
| `standard` | `RBAC` | None |
| `kb_query` | `RBAC` | `rbac` |
| `kb_query` | `role based access control` | `rbac` |
| `kb_query` | `attribute based access control` | `abac` |

All four searches returned the listed document IDs on Elasticsearch 9.6.0.
Use the two-document fixture to check match behavior before evaluating
ranking on a representative corpus.

Compare retrieval with and without the rule. Include a query for each
spelling and a control query such as “attribute based access control.”
Check whether both equivalent queries surface the expected page and the
control query still surfaces its own relevant evidence. Keep the judged
questions and retrieval cutoff fixed across both runs.

## Result shape

Search results should include enough metadata for an agent to decide what to fetch:

```json
{
  "id": "knowledge-bases/provenance-trust-and-freshness",
  "title": "Provenance, trust, and freshness",
   "path": "knowledge/ai/ai-tooling/knowledge-bases/provenance-trust-and-freshness.md",
  "section": "Reconciliation state",
  "summary": "Tracks producer revisions, hashes, renderer versions, affected concepts, and reconciliation status.",
  "status": "stable",
  "trust_tier": "human-reviewed",
  "stale_after": "2026-11-08",
  "source_authority": "reviewed internal decision",
  "byte_size": 1840
}
```

What it does: lets the agent choose a bounded fetch based on relevance, authority, trust, freshness, and size.

## Retrieval budgets

Define budgets per deployment. Do not invent universal numeric limits.

Useful budgets include:

| Budget | What to measure |
| --- | --- |
| Maximum search hits | Number of candidate results returned. |
| Maximum snippet size | Bytes or approximate tokens per result snippet. |
| Maximum returned bytes | Total bytes returned per search or fetch. |
| Approximate token budget | Tokens consumed before the model starts answering. |
| Maximum follow-up fetch depth | Number of additional linked sections an agent may fetch without a new reason. |
| Maximum reranker calls | Cost and latency ceiling for semantic reranking. |

Calibrate budgets empirically with golden questions. Raise budgets only when failures show the expected evidence is outside the current boundary.

## Chunking guidance

- Chunk by Markdown heading when possible.
- Preserve path, title, heading, concept ID, source IDs, trust, freshness, and lifecycle metadata on every chunk.
- Keep command examples outside tables so chunks include runnable context.
- Avoid giant tables with long cells.
- Add aliases and common search terms to summaries or frontmatter, not as hidden prompt instructions.
- Use stable section IDs or heading anchors where the serving layer supports them.

## Anti-patterns

| Anti-pattern | Why it fails |
| --- | --- |
| Search returns full documents | Wastes tokens and hides ranking errors. |
| Semantic-only retrieval with no lexical fallback | Fails exact identifiers, commands, filenames, and error strings. |
| Filtering after retrieval | May retrieve unauthorized content before dropping it. |
| Embeddings treated as source of truth | Embeddings cannot be reviewed as authoritative knowledge. |
| No search-miss tracking | The corpus never learns what users and agents cannot find. |
| No corpus revision in results | Answers cannot be reproduced against a known knowledge state. |

## Validation

Test retrieval with a golden question dataset. Each question should define:

- Expected relevant concept IDs.
- Expected source IDs when applicable.
- Required authority or freshness constraints.
- Whether section-level retrieval is enough.
- Maximum acceptable search and fetch cost for the deployment.

A useful target for this repository's example architecture is that the expected authoritative concept appears within the top 3 retrieval results for golden-set questions. This is an architecture target, not a universal sufficiency claim.

## Related links

- [RAG implementation series and executable baseline](../../../llm/rag/index.md)

- [Reference architecture](reference-architecture.md)
- [Evaluation and quality](evaluation-and-quality.md)
- [Security and governance](security-and-governance.md)
- [Back to agent knowledge bases](index.md)
- [Back to AI tooling](../index.md)
- [Back to root index](../../../../README.md)

[^sentence-transformers-retrieve-rerank]: [Sentence Transformers retrieve and rerank guide](https://github.com/huggingface/sentence-transformers/blob/main/examples/sentence_transformer/applications/retrieve_rerank/README.md)

[^elastic-synonym-graph]: [Elasticsearch synonym graph token filter](https://www.elastic.co/docs/reference/text-analysis/analysis-synonym-graph-tokenfilter).
[^elastic-analyze]: [Elasticsearch Analyze API](https://www.elastic.co/docs/api/elasticsearch/operation/operation-indices-analyze).
[^elastic-match-query]: [Elasticsearch match query](https://www.elastic.co/docs/reference/query-languages/query-dsl/query-dsl-match-query).
