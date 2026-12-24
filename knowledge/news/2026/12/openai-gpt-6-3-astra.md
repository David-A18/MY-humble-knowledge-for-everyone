---
type: News Brief
title: OpenAI releases GPT-6.3 Astra with direct audio input
description: OpenAI's new flagship model accepts audio directly and can keep working across many tool calls; long requests cost more.
tags: [news, ai, llm, pricing]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-24
stale_after: 2027-03-24
sources:
  - id: openai-announcement
    resource: https://openai.com/index/introducing-gpt-6-3-astra/
    title: Introducing GPT-6.3 Astra
  - id: openai-model-page
    resource: https://developers.openai.com/api/docs/models/gpt-6.3-astra
    title: GPT-6.3 Astra model documentation
---

# OpenAI releases GPT-6.3 Astra with direct audio input

## What happened

On 11 December 2026, OpenAI released GPT-6.3 Astra as its new flagship model. It
says usage limits are three times those of GPT-6.2 Astra for ChatGPT Plus, Pro,
and Business users.[^openai-announcement] It follows
[GPT-6.2 Astra and Sol](../11/openai-gpt-6-2-astra-and-sol.md), released in
November.

## Why it matters

- **New input:** the Responses API accepts audio directly and has a tool for
  examining video.[^openai-model-page]
- **Longer work:** persistent reasoning lets the model work toward a goal across
  several tool calls. That can also use more tokens.[^openai-model-page]
- **Price steps:** standard use costs $8 per million input tokens and $40 per
  million output tokens. Above 272,000 input tokens, the whole request moves to
  $16 and $60.[^openai-model-page]

## What to do

- Check the size of your largest requests. Crossing 272,000 input tokens doubles
  the input price for the entire request.
- Set a budget limit before you try persistent reasoning.
- Test with your own examples before you replace a model that works. The
  [RAG evaluation guide](../../../llm/rag/evaluation-security-and-operations.md)
  shows one way to compare answers.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^openai-announcement]: [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
[^openai-model-page]: [GPT-6.3 Astra model documentation](https://developers.openai.com/api/docs/models/gpt-6.3-astra)
