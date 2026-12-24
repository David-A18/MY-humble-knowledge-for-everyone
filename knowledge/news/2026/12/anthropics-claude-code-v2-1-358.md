---
type: News Brief
title: Claude Code improves Git Bash removal checks on Windows
description: On Windows, Claude Code can check a Git Bash removal command in auto
  mode when an earlier directory change determines where the command runs.
tags:
- news
- ai
- ai-tools
- coding-agents
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-24
stale_after: 2027-03-24
sources:
- id: release
  resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.358
  title: Claude Code v2.1.358 release notes
- id: tagged-commit
  resource: https://github.com/anthropics/claude-code/commit/ff48a07d3757af172f872b73df0d97143f0330d9
  title: Upstream commit resolved from the release tag
---

# Claude Code improves Git Bash removal checks on Windows

## What happened

Anthropic published Claude Code v2.1.358 on 2026-12-24.[^release][^tagged-commit]
On Windows, Claude Code can check a Git Bash removal command in auto mode when an earlier directory change determines where the command runs.[^release]

## Why it matters

Windows users working in Git Bash may see fewer requests for approval or refusals for this shell pattern.[^release]

## What to do

If this affected your workflow, check the installed Claude Code version and review the release notes before retrying in a disposable directory.[^release]

## Related links

- [Monthly index](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^release]: [Upstream release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.358)
[^tagged-commit]: [Commit resolved from the release tag](https://github.com/anthropics/claude-code/commit/ff48a07d3757af172f872b73df0d97143f0330d9)
