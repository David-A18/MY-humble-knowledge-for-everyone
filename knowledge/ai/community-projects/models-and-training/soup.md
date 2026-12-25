---
type: "How-to Guide"
title: "Soup: train a model on a small graphics card"
description: "Soup, by Alpamys Makazhan, adapts an open AI model to your examples from one settings file, even with 4 GB of graphics memory. How to use it, what it needs, and its limits."
tags: [ai, community-projects, fine-tuning, local-ai, open-models]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/MakazhanAlpamys/Soup
    title: "MakazhanAlpamys/Soup repository and README"
  - id: hn
    resource: https://news.ycombinator.com/item?id=49166984
    title: "Hacker News discussion of Soup"
---

# Soup: train a model on a small graphics card

Soup adapts an existing open model to your own examples, which is called fine-tuning. Its special feature is that it can do this with an 8-billion-parameter model on a graphics card with only 4 GB of memory. It does not train a model from nothing.

## Who made it

| | |
| --- | --- |
| Project | [MakazhanAlpamys/Soup](https://github.com/MakazhanAlpamys/Soup) |
| Made by | Alpamys Makazhan and contributors |
| Licence | Apache-2.0. The model you adapt has its own licence |

## The idea

Normally the whole model must fit on the graphics card. With layer streaming, Soup keeps it in the computer's main memory and sends one layer at a time to the card. Only a small add-on is trained, and the original model does not change.

colibrì uses a similar trick, but only to run models. Soup changes them.

## How to use it

You need Python 3.11 to 3.13.

```bash
pip install "soup-cli[train]"
soup doctor
soup init --template chat
soup train
soup chat --model ./output
```

What it does: installs Soup, checks your computer, writes a settings file, trains with it, and lets you talk to the result.

For a small card, turn on streaming in the settings file:

```yaml
stream_layers: true
```

What it does: sends the model to the card one layer at a time. The project marks this feature as beta.[^repo]

No graphics card? The project has a notebook, `notebooks/proof-4gb.ipynb`, that shows the 4 GB limit on a free Google Colab machine.

To use the result in other programs, export it:

```bash
soup export --model ./output --format gguf --quant q4_k_m
```

What it does: writes a smaller file in GGUF, a format that many local AI programs can open.

## What it really needs

| | |
| --- | --- |
| Graphics memory with streaming | 3.32 GB at most, in the author's test with Llama 3.1 8B on a 4 GB laptop card |
| Main memory | About 16 GB for an 8-billion model, says the author[^hn] |
| Without streaming | 8 GB or more of graphics memory for a 7-billion model |
| Your examples | Clean and typical of the task. Quality matters more than number |

The last line is general advice, not a figure from the project.

## What people say

In the [Hacker News discussion](https://news.ycombinator.com/item?id=49166984):[^hn]

- **The author** was open about the limits: do not buy a 4 GB card for this. When a model fits on the card, normal training is faster, 1.43 times in one small test.
- **simonw** asked how much data you need, which is the right first question.
- **user_7832** noticed that many comments in the thread looked machine-written. So read the number of comments as noise.

## When to use something else

Fine-tuning teaches style and format well. It is a poor way to add facts that change. For those, let the model look things up: see [RAG](../../../llm/rag/index.md). Try a better prompt with a few examples first, because it takes minutes.

## Evidence and limits

This page was written from the repository and the discussion, read on 25 December 2026. Nothing was trained here. The memory figures are the author's, and no independent test was found.

## Related links

- [colibrì: run very large models](colibri.md)
- [Nested Learning: learning without forgetting](nested-learning.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to models and training](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [MakazhanAlpamys/Soup repository and README](https://github.com/MakazhanAlpamys/Soup)
[^hn]: [Hacker News discussion of Soup](https://news.ycombinator.com/item?id=49166984)
