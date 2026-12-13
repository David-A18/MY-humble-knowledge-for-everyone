---
type: News Brief
title: Claude Code can resume stopped or failed workflows
description: Claude Code v2.1.345 adds a way to resume workflows from the workflow picker while keeping completed agent work.
tags: [news, ai-tools, coding-agents, workflows]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-12
stale_after: 2027-03-12
sources:
  - id: claude-release
    title: Claude Code v2.1.345 release notes
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.345
  - id: claude-commit
    title: Commit resolved from the Claude Code v2.1.345 tag
    resource: https://github.com/anthropics/claude-code/commit/5efafcb7de1a3075ecef3e21e3097e7e9831417a
---

# Claude Code can resume stopped or failed workflows

## What happened

Anthropic released Claude Code v2.1.345 on December 10, 2026. The release
lets users resume a failed or manually stopped workflow by pressing `p`
in `/workflows`. Agents that completed their work stay completed when the
workflow resumes.[^claude-release][^claude-commit]

## Why it matters

For a workflow with several agents, you can continue after an interruption
without repeating work from agents that already finished.[^claude-release]

## What to do

Try it on a disposable workflow. Let one agent finish, stop the workflow,
then open `/workflows` and press `p` to resume. Check that the completed
agent stays finished.[^claude-release]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^claude-release]: [Claude Code v2.1.345 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.345)
[^claude-commit]: [Commit resolved from the Claude Code v2.1.345 tag](https://github.com/anthropics/claude-code/commit/5efafcb7de1a3075ecef3e21e3097e7e9831417a)
