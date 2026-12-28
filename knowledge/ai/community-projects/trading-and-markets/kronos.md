---
type: "Explanation"
title: "Kronos: an AI model for price charts"
description: "Kronos is an open model that continues price charts the way a language model continues text. What it can do, why it does not replace Bloomberg, how to try it, and mixed results."
tags: [ai, community-projects, finance, forecasting, open-models]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/shiyu-coder/Kronos
    title: "shiyu-coder/Kronos repository and README"
  - id: paper
    resource: https://arxiv.org/abs/2508.02739
    title: "Kronos: A Foundation Model for the Language of Financial Markets"
  - id: good
    resource: https://github.com/shiyu-coder/Kronos/issues/78
    title: "Issue 78, a user reports good results after fine-tuning"
  - id: bad
    resource: https://github.com/shiyu-coder/Kronos/issues/299
    title: "Issue 299, a user reports results no better than chance"
---

# Kronos: an AI model for price charts

Kronos is an open AI model trained on price charts from more than 45 exchanges. You give it past prices, and it produces possible next ones. It is a research tool, not a way to know the future, and nothing on this page is financial advice.

It is sometimes presented as a replacement for Bloomberg. It is not one. A Bloomberg terminal supplies live prices, news, company data, messaging and trading. Kronos supplies none of these: you bring the data, and it gives you a forecast.

## Who made it

| | |
| --- | --- |
| Project | [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) |
| Made by | Yu Shi and co-authors. The full list is on the [paper](https://arxiv.org/abs/2508.02739) |
| Licence | MIT |
| Published | AAAI 2026, according to the project |

## The idea

A language model learns which word tends to follow others. Kronos does this with candles: the opening, highest, lowest and closing price of a period, often with the volume. It turns each candle into tokens, then predicts the next ones. The training data had more than 12 billion candles.[^paper]

## The models

| Model | Size | Candles it can read | Open? |
| --- | ---: | ---: | --- |
| mini | 4.1 million parameters | 2,048 | Yes |
| small | 24.7 million | 512 | Yes |
| base | 102.3 million | 512 | Yes |
| large | 499.2 million | 512 | No |

These are small by today's standards, so an ordinary computer can run them.[^repo]

## How to try it

You need Python 3.10 or later. Download the repository, install its `requirements.txt`, and run this from its folder:

```python
from model import Kronos, KronosTokenizer, KronosPredictor

tokenizer = KronosTokenizer.from_pretrained("NeoQuasar/Kronos-Tokenizer-base")
model = Kronos.from_pretrained("NeoQuasar/Kronos-small")
predictor = KronosPredictor(model, tokenizer, max_context=512)
```

What it does: downloads the small model and prepares it. Then call `predictor.predict(...)` with a table of past prices, their times, and the times you want. The README has a complete example.

To see how good it is, hide the last part of your data, predict it, and compare. Then compare with the simplest guess: that the price stays the same.

## What people say

- **The authors** report that Kronos ranks future returns far better than earlier general models: 93% higher on their measure.[^paper] A large rise from a small number can still be small, so look at the actual values in the paper.
- **A positive user.** In issue 78, someone who trained it further on their own data was pleased with how well predictions followed the results.[^good]
- **A negative user.** In issue 299, someone spent more than a month on settings and data, and concluded that a coin flip would do as well.[^bad]

Both are single reports. No independent evaluation was found.

## Before you trust a forecast

- The authors say their example is a demonstration, not a production trading system.[^repo]
- A good test on old data often fails with real money, because of fees, delays, and settings chosen after seeing the answer.
- A smooth line looks certain. Ask for many samples and look at how far apart they are.

## Evidence and limits

This page was written from the repository, the paper's summary and two user reports, read on 25 December 2026. The two reports are in Chinese and were read in translation. The model was not run here.

## Related links

- [Day Trader skill](day-trader-skill.md)
- [colibrì: run very large models](../models-and-training/colibri.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to trading and markets](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [shiyu-coder/Kronos repository and README](https://github.com/shiyu-coder/Kronos)
[^paper]: [Kronos: A Foundation Model for the Language of Financial Markets](https://arxiv.org/abs/2508.02739)
[^good]: [Issue 78, a user reports good results after fine-tuning](https://github.com/shiyu-coder/Kronos/issues/78)
[^bad]: [Issue 299, a user reports results no better than chance](https://github.com/shiyu-coder/Kronos/issues/299)
