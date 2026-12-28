---
type: "Explanation"
title: "Nested Learning: how a model could learn without forgetting"
description: "Google Research's Nested Learning explained simply: why AI models forget old skills when they learn new ones, the idea of memories with different speeds, and its limits."
tags: [ai, community-projects, continual-learning, research, memory]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: blog
    resource: https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/
    title: "Introducing Nested Learning, Google Research, 7 November 2025"
  - id: paper
    resource: https://arxiv.org/abs/2512.24695
    title: "Nested Learning: The Illusion of Deep Learning Architectures"
  - id: hn
    resource: https://news.ycombinator.com/item?id=46182031
    title: "Hacker News discussion of Nested Learning"
---

# Nested Learning: how a model could learn without forgetting

When an AI model learns something new, it can lose something it knew before. Nested Learning, from Google Research, suggests building a model from parts that learn at different speeds, so new facts can arrive quickly while old knowledge changes slowly. It is a research idea with promising first results, not a tool you can install.

## Who made it

| | |
| --- | --- |
| Article | [Introducing Nested Learning](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/), by Ali Behrouz and Vahab Mirrokni |
| Paper | [Nested Learning: The Illusion of Deep Learning Architectures](https://arxiv.org/abs/2512.24695), with Meisam Razaviyayn and Peilin Zhong, NeurIPS 2025 |
| Made at | Google Research |

## The problem

A chat model learns in two ways today. Its training gives it fixed knowledge, and your conversation gives it notes that disappear at the end. Nothing in between turns today's conversation into lasting knowledge.

If you simply keep training it on new material, it may get worse at old tasks. This is called catastrophic forgetting.[^blog]

## The idea

Think of how you remember:

| Speed | In a person | In the model |
| --- | --- | --- |
| Fast | The phone number you just heard | A part that updates all the time |
| Medium | What you did this week | A part that updates sometimes |
| Slow | How to ride a bicycle | A part that rarely changes |

The table is our comparison. The article's own version is that a model is not one learning process but several, one inside another, each with its own speed.

Three things follow from it:[^blog][^paper]

1. **The structure and the training rule are the same kind of thing.** Both are learning at some level, so they can be designed together.
2. **The training rule can have a memory too.** The authors call this a deep optimizer.
3. **Memory can be a range, not two boxes.** They call this a continuum memory system.

## What they found

The team built a test model named Hope. They report that it predicted text better and handled long texts better than several known designs, including a standard Transformer.[^blog] These are the authors' own results, at research scale.

## What you can use today

You cannot give a chat model this kind of memory yourself. You can copy the principle in how you keep information:

- **Fast:** the conversation.
- **Medium:** a handover note, or a memory tool such as [claude-mem](../memory-and-search/claude-mem.md).
- **Slow:** a reviewed knowledge base or project file, changed on purpose.

Move something to the slower level only when it has proved useful more than once. This is our suggestion, not a claim from the paper.

## What people say

The [Hacker News discussion](https://news.ycombinator.com/item?id=46182031) shows wide interest.[^hn] Interest is not proof. The test that matters is whether other teams get the same results with large models, and none was found for this page.

## Evidence and limits

This page was written from the Google article and the paper's summary, read on 25 December 2026. We did not reproduce any result, and this short explanation leaves out the mathematics.

## Related links

- [Soup: train a model on a small graphics card](soup.md)
- [Agent knowledge bases](../../ai-tooling/knowledge-bases/index.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to models and training](index.md)
- [Back to root index](../../../../README.md)

[^blog]: [Introducing Nested Learning, Google Research, 7 November 2025](https://research.google/blog/introducing-nested-learning-a-new-ml-paradigm-for-continual-learning/)
[^paper]: [Nested Learning: The Illusion of Deep Learning Architectures](https://arxiv.org/abs/2512.24695)
[^hn]: [Hacker News discussion of Nested Learning](https://news.ycombinator.com/item?id=46182031)
