---
type: "How-to Guide"
title: "colibrì: run very large models on an ordinary computer"
description: "colibrì keeps most of a huge AI model on disk and loads only the parts it needs. How to start, how fast it really is, and when a smaller model is the better choice."
tags: [ai, community-projects, local-ai, inference, open-models]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/JustVugg/colibri
    title: "JustVugg/colibri repository and README"
  - id: hn
    resource: https://news.ycombinator.com/item?id=48842459
    title: "Hacker News discussion of colibrì"
---

# colibrì: run very large models on an ordinary computer

colibrì runs models that are much bigger than your computer's memory. It keeps the part used all the time in memory and reads the rest from disk when needed. The largest models do run this way, but very slowly, so start with a small one.

colibrì runs models that already exist. To train one on a small graphics card, see [Soup](soup.md).

## Who made it

| | |
| --- | --- |
| Project | [JustVugg/colibri](https://github.com/JustVugg/colibri) |
| Made by | The GitHub user JustVugg and contributors |
| Licence | Apache-2.0. Each model has its own licence |

## The idea

Many large models are a "mixture of experts": a team of specialists where only a few work on each word. colibrì keeps the shared part in memory and leaves the experts on disk. It is like keeping one book open on the desk and fetching others from the shelf. The disk becomes the slow part.

## How to start

You need at least 8 GB of memory, 16 GB is better, and 22 GB of free disk for the smallest setup.[^repo]

On Linux or macOS:

```bash
git clone https://github.com/JustVugg/colibri
cd colibri
./start-here.sh --list
./start-here.sh
```

What it does: downloads the project, lists the models, then guides you through the first run. On Windows, download the ZIP from the project page and open `START-HERE.bat`.

Once it runs, other tools can use it at `http://127.0.0.1:8000/v1`, in the same format as the OpenAI API.

## How fast is it?

These are the project's own figures. The last model fits in memory, which is why it is fast. A token is roughly three quarters of an English word.[^repo]

| Model | Computer | Tokens each second |
| --- | --- | ---: |
| GLM-5.2, a 429 GB download | Laptop with 25 GB of memory, first run | 0.05 to 0.1 |
| GLM-5.2 | Ryzen AI Max+ 395 with 128 GB | 1.83 |
| Qwen3.6-35B | Processor only | 6.0 |
| Qwen3.6-35B | RTX 3070 graphics card | 30 |
| Qwen3-Coder-30B, a 17.7 GB download | Processor only, with 18 GB of free memory | about 26 |

At 0.1 tokens a second, a 100-word answer takes more than 20 minutes. At 30, it takes about five seconds.

## What people say

The [Hacker News discussion](https://news.ycombinator.com/item?id=48842459) had 240 comments:[^hn]

- Many readers admired the idea and the engineering.
- **walrus01** said the slowest speeds are not usable for much.
- **efficax** measured 0.44 tokens a second on a Threadripper, below the project's estimate.
- **voidmain0001** worried about wear on the disk. Reading wears a drive far less than writing, but watch its health if you use it all day.

## When to use something else

For daily work, choose a model that fits in your memory, in colibrì or in another program. It will be many times faster. Use disk streaming to explore a very large model, for a private job that can run overnight, or to learn how these models work.

## Evidence and limits

This page was written from the repository and the discussion, read on 25 December 2026. Nothing was run here. The waiting times were calculated from the speeds in the table.

## Related links

- [Soup: train a model on a small graphics card](soup.md)
- [OmniRoute](../tools-and-tokens/omniroute.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to models and training](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [JustVugg/colibri repository and README](https://github.com/JustVugg/colibri)
[^hn]: [Hacker News discussion of colibrì](https://news.ycombinator.com/item?id=48842459)
