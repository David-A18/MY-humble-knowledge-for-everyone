---
type: News Brief
title: Codex Cloud adds a searchable picker for installed ChatGPT plugins
description: Codex CLI 0.177.0 lets Cloud users find installed ChatGPT plugins and mention them from the composer.
tags: [news, ai-tools, codex, plugins]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-13
stale_after: 2027-03-13
sources:
  - id: codex-release
    title: OpenAI Codex CLI 0.177.0 release notes
    resource: https://github.com/openai/codex/releases/tag/rust-v0.177.0
  - id: codex-picker
    title: Codex Cloud plugin picker implementation
    resource: https://github.com/openai/codex/pull/66589
---

# Codex Cloud adds a searchable picker for installed ChatGPT plugins

## What happened

OpenAI released Codex CLI 0.177.0 on December 11, 2026. In a Cloud
session, `/plugins` opens a searchable list of ChatGPT plugins installed
on the signed-in account. The same list supplies plugin mentions in the
composer's autocomplete.[^codex-release][^codex-picker]

## Why it matters

You can check which installed plugins the Cloud session sees and review
a plugin's details without discarding your draft prompt.[^codex-picker]

## What to do

In a Cloud session, open `/plugins` and look for a plugin you already
use. Return to the composer and check that autocomplete offers it. If
you changed your ChatGPT sign-in, reopen Cloud and check the picker
again.[^codex-release][^codex-picker]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^codex-release]: [OpenAI Codex CLI 0.177.0 release notes](https://github.com/openai/codex/releases/tag/rust-v0.177.0)
[^codex-picker]: [Codex Cloud plugin picker implementation](https://github.com/openai/codex/pull/66589)
