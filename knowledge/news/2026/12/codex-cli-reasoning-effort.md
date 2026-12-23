---
type: News Brief
title: Codex CLI adds a reasoning effort flag
description: Codex CLI 0.180.0 adds a per-invocation reasoning effort option for exec and review.
tags: [news, codex, ai-tools]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-23
stale_after: 2027-03-23
sources:
  - id: codex-cli-release
    title: Codex CLI 0.180.0 release notes
    resource: https://github.com/openai/codex/releases/tag/rust-v0.180.0
  - id: codex-effort-change
    title: Upstream exec and review effort flag change
    resource: https://github.com/openai/codex/pull/68370
---

# Codex CLI adds a reasoning effort flag

## What changed

Codex CLI 0.180.0 added `--effort` to `codex exec` and `codex review`.
The release also lists verbosity and reasoning summary options for
local runs.[^codex-cli-release]

## Why it matters

Scripts that run Codex can make the requested reasoning effort visible
in the invocation. This gives reviewers a way to see the intended setting
when comparing runs or reviewing changes to a job.[^codex-effort-change]

## What to check

Before updating a script, confirm that the installed CLI exposes the
option on the subcommand the script calls. If the script must support
older installations, keep the existing invocation until those runners
have been upgraded.[^codex-cli-release][^codex-effort-change]

The released Windows binary reported version `0.180.0`.
Both `codex exec --help` and `codex review --help` listed
`--effort <LEVEL>`. This check covered CLI help output.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^codex-cli-release]: [Codex CLI 0.180.0 release notes](https://github.com/openai/codex/releases/tag/rust-v0.180.0).
[^codex-effort-change]: [Upstream exec and review effort flag change](https://github.com/openai/codex/pull/68370).
