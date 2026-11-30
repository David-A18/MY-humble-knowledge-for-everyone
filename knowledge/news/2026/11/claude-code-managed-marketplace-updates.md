---
type: News Brief
title: Claude Code flags an upcoming marketplace update default
description: Anthropic announced that managed plugin marketplaces will update automatically by default in a future Claude Code release.
tags: [news, ai, ai-tools, claude-code, plugins]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-11-30
stale_after: 2027-02-28
sources:
  - id: claude-release
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.331
    title: Claude Code v2.1.331 release notes
  - id: claude-status
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.329
    title: Claude Code v2.1.329 release notes
---

# Claude Code flags an upcoming marketplace update default

## What happened

The Claude Code v2.1.331 release notes announced a future default for plugin
marketplaces configured through managed `extraKnownMarketplaces`. Anthropic
said automatic updates would become the default in a release on or after
30 November 2026. The announcement gives an earliest date and does not name
the version that activates the default.[^claude-release]

## Why it matters

Teams that expect to control when a managed marketplace updates should
review entries that omit `autoUpdate`. Anthropic documents setting
`"autoUpdate": false` on an entry to opt it out.[^claude-release]

## What to do

Check the release notes for the version your team plans to deploy. Review
each managed marketplace entry against your update policy and test the
settings on one managed workstation before a wider rollout.[^claude-release]

Anthropic added a Marketplace auto-update row to `/status` in v2.1.329.
When available, use it to identify managed marketplaces that receive no
automatic updates and see the reason reported by the client.[^claude-status]

## Related links

- [November 2026](index.md)
- [News](../../index.md)
- [Create AI tools for Claude and Codex](../../../ai/ai-tooling/create-ai-tools-for-claude-and-codex.md)
- [Knowledge home](../../../index.md)

[^claude-release]: [Claude Code v2.1.331 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.331)
[^claude-status]: [Claude Code v2.1.329 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.329)
