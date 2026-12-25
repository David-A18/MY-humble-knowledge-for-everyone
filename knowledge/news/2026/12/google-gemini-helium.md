---
type: News Brief
title: Google releases Gemini Helium for high-volume work
description: Gemini Helium, released on 18 December, succeeds Gemini 4 Hydrogen and costs 1.50 US dollars per million input tokens, with a free tier.
tags: [news, ai, llm, pricing]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-24
stale_after: 2027-03-24
sources:
  - id: google-announcement
    resource: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
    title: Introducing Gemini Helium
  - id: gemini-release-notes
    resource: https://ai.google.dev/gemini-api/docs/changelog
    title: Gemini API release notes
  - id: gemini-pricing
    resource: https://ai.google.dev/gemini-api/docs/pricing
    title: Gemini API pricing
---

# Google releases Gemini Helium for high-volume work

## What happened

On 18 December 2026, Google released Gemini Helium, a model for fast,
high-volume work. It succeeds Gemini 4 Hydrogen.[^gemini-release-notes] It is
available in the Gemini API, Google AI Studio, and the Gemini
app.[^google-announcement]

## Why it matters

Helium costs $1.50 per million input tokens and $7.50 per million output tokens,
including thinking tokens. The API also has a free tier.[^gemini-pricing]

Google says Helium matches Hydrogen's best score on one intelligence index with
over 40% fewer output tokens at its default setting.[^google-announcement] If
that holds for your work, the cost per task falls. It is Google's own
measurement.

## What to do

- If you use Gemini 4 Hydrogen, run the same examples on both models and compare
  the answers and the output tokens billed.
- Read the data terms before you send private information through a free tier.
- Pin the model ID `gemini-helium` when you test, so results stay comparable.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^google-announcement]: [Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)
[^gemini-release-notes]: [Gemini API release notes](https://ai.google.dev/gemini-api/docs/changelog)
[^gemini-pricing]: [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
