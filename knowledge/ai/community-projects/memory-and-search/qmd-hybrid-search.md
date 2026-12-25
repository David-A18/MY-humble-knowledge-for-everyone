---
type: "How-to Guide"
title: "Hybrid search on your own notes with QMD"
description: "Hybrid search joins exact words with meaning, then re-orders the best results. How it works, and how to use it on your own computer with QMD by Tobi Lütke."
tags: [ai, community-projects, hybrid-search, retrieval, local-ai]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/tobi/qmd
    title: "tobi/qmd repository and README"
  - id: hn-a
    resource: https://news.ycombinator.com/item?id=49231184
    title: "Hacker News comment on searching journals with QMD"
  - id: hn-b
    resource: https://news.ycombinator.com/item?id=48463395
    title: "Hacker News comment by a QMD user"
---

# Hybrid search on your own notes with QMD

Hybrid search runs two searches at once, one for exact words and one for meaning, and joins the results. It finds more than either one alone. QMD is a free tool that does this for your notes and documents, on your own computer.

## Who made it

| | |
| --- | --- |
| Project | [tobi/qmd](https://github.com/tobi/qmd) |
| Made by | Tobi Lütke and contributors |
| Licence | MIT |

Hybrid search itself is a general method, not one project. QMD is the example here because it is open, runs locally and shows every step.

## Why two searches

You search for "how do we get money back to a customer".

| Search | Finds | Misses |
| --- | --- | --- |
| Exact words (BM25) | Pages with "money" and "customer", or an exact code such as `ERR-4012` | A page that only says "refund policy" |
| Meaning (vectors) | "Refund policy", although no word matches | Exact codes and rare names |

The hybrid method then takes two more steps:

1. **Join.** Each page gets points for its place in each list. A page that is high in both wins. This is called reciprocal rank fusion.
2. **Re-order.** A small model reads the best few against your question and sorts them again.

## How to use it

You need Node.js 22 or later. The first run downloads three small models, about 2 GB in total.[^repo]

```bash
npm install -g @tobilu/qmd
qmd collection add ~/notes --name notes
qmd context add qmd://notes "My work notes and decisions"
qmd embed
```

What it does: installs QMD, adds a folder, describes it in a sentence, and prepares it for search by meaning.

```bash
qmd search "ERR-4012"
qmd vsearch "getting money back to a customer"
qmd query "how do refunds work?"
```

What it does: searches by exact words, then by meaning, then with the full hybrid method.

Use `search` for codes and names, because it is the fastest. Use `query` for real questions.

To give an agent the same search in Claude Code:

```bash
claude plugin marketplace add tobi/qmd
claude plugin install qmd@qmd
```

What it does: adds QMD's plugin, so Claude can search your collections.

## What people say

- **kandros** on Hacker News uses it on more than twenty years of journals.[^hn-a]
- **bachittle** also reported a good experience.[^hn-b]
- **A limit from its issue tracker:** the re-ordering step was very slow on a computer without a graphics card, for text not in English. See [issue 239](https://github.com/tobi/qmd/issues/239).

## Before you use it

- For notes in other languages, read the README's advice on choosing another model. The default one covers some languages poorly.
- QMD can also run as a web service, and that service has no password. Keep it on your own computer.
- Run `qmd embed` again after you add or change files.

## Evidence and limits

This page was written from the repository and the linked comments, read on 25 December 2026. Nothing was installed here, and the example searches are ours. No independent test of QMD's quality was found.

## Related links

- [Retrieval and reranking](../../../llm/rag/retrieval-and-reranking.md)
- [Graphify](graphify.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to memory and search](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [tobi/qmd repository and README](https://github.com/tobi/qmd)
[^hn-a]: [Hacker News comment on searching journals with QMD](https://news.ycombinator.com/item?id=49231184)
[^hn-b]: [Hacker News comment by a QMD user](https://news.ycombinator.com/item?id=48463395)
