---
type: News Brief
title: Codex CLI adds a reasoning-effort flag for exec and review
description: Codex CLI 0.180.0 adds a reasoning-effort flag to the exec and review
  commands.
tags:
- news
- open-source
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
  resource: https://github.com/openai/codex/releases/tag/rust-v0.180.0
  title: Codex CLI 0.180.0 release notes
- id: tagged-commit
  resource: https://github.com/openai/codex/commit/cc8ab2ea5654c15673ca3095fee461c88429a0c3
  title: Upstream commit resolved from the release tag
---

# Codex CLI adds a reasoning-effort flag for exec and review

## What happened

Upstream published this release on 2026-12-23.[^release][^tagged-commit]
Codex CLI 0.180.0 adds a reasoning-effort flag to the exec and review commands.[^release]

## Why it matters

Scripts that start Codex runs can state the requested reasoning effort directly in the command.[^release]

## What to do

Check the installed version and look for the effort flag in the output of `codex exec --help` or `codex review --help` before updating a script.[^release]

## Related links

- [Monthly index](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^release]: [Upstream release notes](https://github.com/openai/codex/releases/tag/rust-v0.180.0)
[^tagged-commit]: [Commit resolved from the release tag](https://github.com/openai/codex/commit/cc8ab2ea5654c15673ca3095fee461c88429a0c3)
