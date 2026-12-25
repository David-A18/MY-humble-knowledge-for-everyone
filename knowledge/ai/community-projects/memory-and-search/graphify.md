---
type: "How-to Guide"
title: "Graphify: a map of your code that an agent can ask"
description: "Graphify turns a project into a graph of files, functions and links, so an agent can ask how parts connect. How to install the right package, use it, and judge its claims."
tags: [ai, community-projects, knowledge-graph, coding-agents, search]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/Graphify-Labs/graphify
    title: "Graphify-Labs/graphify repository and README"
  - id: hn-a
    resource: https://news.ycombinator.com/item?id=47798878
    title: "Hacker News comment by a Graphify user"
  - id: hn-b
    resource: https://news.ycombinator.com/item?id=50442899
    title: "Hacker News comment with a different measurement"
---

# Graphify: a map of your code that an agent can ask

Graphify reads a project and builds a map of it: files, functions, documents, and how they connect. An agent can then ask the map a question, instead of opening file after file. It fits large or unfamiliar projects best.

## Who made it

| | |
| --- | --- |
| Project | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) |
| Made by | Graphify Labs, with safishamsi as the main contributor |
| Licence | Apache-2.0. There is also a paid hosted service |

## How it works

Code is read on your computer by a parser, without an AI model. Each link in the map is marked as found in the code (`EXTRACTED`) or guessed (`INFERRED`). That mark is the best part of the design, because you can see what to trust.

Documents, PDFs and images are different: they need a model, so their content goes to your assistant or to the provider whose key you set.[^repo]

## How to use it

You need Python 3.11.5 or later, up to 3.14.

```bash
uv tool install graphifyy
graphify install
```

What it does: installs the tool and connects it to your coding agent. The package name has two letters y at the end. The README says other similar names are not theirs, so type it with care.

In your agent, build the map with `/graphify .`, then ask:

```bash
graphify query "where do we check that a user may delete a file?"
graphify path LoginForm SessionStore
graphify explain SessionStore
```

What it does: answers a question from the map, shows how two parts connect, and explains one part. The names are examples.

You also get three files in `graphify-out/`: a page to explore the map, a written report and the data. Before you commit them, check that they show nothing private.

## What people say

- **SEJeff** on Hacker News reported far fewer tokens for the same work.[^hn-a]
- **zaterka** measured the opposite: about 5% more tokens. They build a competing tool, so read it with that in mind.[^hn-b]
- **The project's own tests** give mixed results. In one memory test its answers scored 45.3%, below a competitor at 49.7%. In another it tied with ordinary search by meaning, on only 50 questions. Publishing a loss is honest, and the samples are small.[^repo]

The fair reading is that savings depend on the project. Measure on yours: ask the same three questions with and without the map.

## When to use something else

On a small project, the agent can simply read the files. To find text in notes and documents, use [hybrid search](qmd-hybrid-search.md). Rebuild the map after large changes, because an old map gives wrong answers with confidence.

## Evidence and limits

This page was written from the repository and the linked comments, read on 25 December 2026. Nothing was installed here. The scores are the project's own.

## Related links

- [claude-mem](claude-mem.md)
- [QMD and hybrid search](qmd-hybrid-search.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to memory and search](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [Graphify-Labs/graphify repository and README](https://github.com/Graphify-Labs/graphify)
[^hn-a]: [Hacker News comment by a Graphify user](https://news.ycombinator.com/item?id=47798878)
[^hn-b]: [Hacker News comment with a different measurement](https://news.ycombinator.com/item?id=50442899)
