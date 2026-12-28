---
type: News Brief
title: Anthropic releases Claude Opus 5.6 and Sonnet 5.6
description: The 21 December release keeps the previous prices, but thinking can no longer be turned off and some sensitive requests go to an earlier model.
tags: [news, ai, llm, claude-code]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-24
stale_after: 2027-03-24
sources:
  - id: anthropic-announcement
    resource: https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
    title: Introducing Claude Opus 5.6 and Claude Sonnet 5.6
  - id: claude-code-release
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.354
    title: Claude Code 2.1.354 release notes
---

# Anthropic releases Claude Opus 5.6 and Sonnet 5.6

## What happened

On 21 December 2026, Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6.
Prices match the previous versions: Opus costs $4 per million input tokens and
$20 per million output tokens; Sonnet costs $2 and $10. Sonnet 5.6 is now the
default on the free Claude plan.[^anthropic-announcement]

## Why it matters

- **API behavior changed.** Thinking is always on in both models, and a request
  that turns it off returns an error.[^anthropic-announcement]
- **Some requests are redirected.** Safeguards for biology, cybersecurity,
  cryptography, and AI pretraining research can send a request to an earlier
  model. Anthropic says they may also block legitimate
  work.[^anthropic-announcement]
- **Claude Code defaults moved.** Version 2.1.354 uses the new models on most
  plans. Effort levels saved for the 5.5 models do not carry over, and
  Enterprise administrators must turn the new models
  on.[^claude-code-release]

Anthropic also published benchmark gains. Those are the vendor's own
comparisons, so test on your tasks.

## What to do

- Search your code for requests that turn thinking off before you change the
  model ID.
- Compare quality, delay, and total cost on your own examples. The same price
  per token does not mean the same price per task.
- In Claude Code, run `/model` to see which model is active.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^anthropic-announcement]: [Introducing Claude Opus 5.6 and Claude Sonnet 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
[^claude-code-release]: [Claude Code 2.1.354 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)
