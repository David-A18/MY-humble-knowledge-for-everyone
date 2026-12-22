---
type: News Brief
title: Claude Code adds Opus and Sonnet 5.6
description: Check the active model after upgrading Claude Code or enabling Opus and Sonnet 5.6 for an organization.
tags: [news, claude-code, ai-tools]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-21
stale_after: 2027-03-21
sources:
  - id: claude-code-release
    title: Claude Code 2.1.354 release notes
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.354
  - id: claude-code-models
    title: Claude Code model configuration
    resource: https://code.claude.com/docs/en/model-config
---

# Claude Code adds Opus and Sonnet 5.6

## What changed

Anthropic added Opus and Sonnet 5.6 in Claude Code 2.1.354 on December 21.
The release notes say the new versions become defaults on most plans and
providers. Enterprise rollout starts with both models disabled until an
administrator enables them.[^claude-code-release]

## Why it matters

The release can migrate saved Opus and Sonnet 5.5 choices to 5.6 while
leaving explicit model IDs in settings intact. Saved effort and
auto-compaction settings for the 5.5 models do not carry over to the
new versions.[^claude-code-release]

## What to check

Open a new session and check the active model with `/model`. For a managed
deployment, confirm model availability with the administrator and provider
before editing shared defaults. Review effort and auto-compaction settings
if the workflow depended on values saved for 5.5.[^claude-code-release][^claude-code-models]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^claude-code-release]: [Claude Code 2.1.354 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.354).
[^claude-code-models]: [Claude Code model configuration](https://code.claude.com/docs/en/model-config).
