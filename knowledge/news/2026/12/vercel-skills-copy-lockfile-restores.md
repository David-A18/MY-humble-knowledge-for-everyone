---
type: News Brief
title: Vercel Skills adds copy mode for lockfile restores
description: Skills 1.12.2 lets projects restore locked skills as copies for an individual install.
tags: [news, agent-skills, ai-tools]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-22
stale_after: 2027-03-22
sources:
  - id: skills-copy-release
    title: Vercel Skills 1.12.2 release notes
    resource: https://github.com/vercel-labs/skills/releases/tag/v1.12.2
  - id: skills-copy-docs
    title: Vercel Skills 1.12.2 command reference
    resource: https://github.com/vercel-labs/skills/blob/v1.12.2/docs/commands.md
  - id: skills-copy-change
    title: Vercel Skills upstream copy mode change
    resource: https://github.com/vercel-labs/skills/pull/3279
---

# Vercel Skills adds copy mode for lockfile restores

## What changed

Vercel Skills 1.12.2 added `--copy` to `skills install` for lockfile
restores. The flag selects copies over symlinks for that run and keeps
the stored install mode intact.[^skills-copy-release][^skills-copy-change]

## Why it matters

Teams can use the same lockfile on a development machine and in an
environment that needs ordinary directories for agent skills. They can
choose copy mode for that install without committing a change to the
project's recorded install mode.[^skills-copy-docs][^skills-copy-change]

## What to check

In a disposable checkout with a reviewed lockfile, try
`skills install --copy` using version 1.12.2. Check that the selected
agent's skill files are copies and compare the lockfile before and after
the run.[^skills-copy-docs]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^skills-copy-release]: [Vercel Skills 1.12.2 release notes](https://github.com/vercel-labs/skills/releases/tag/v1.12.2).
[^skills-copy-docs]: [Vercel Skills 1.12.2 command reference](https://github.com/vercel-labs/skills/blob/v1.12.2/docs/commands.md).
[^skills-copy-change]: [Vercel Skills upstream copy mode change](https://github.com/vercel-labs/skills/pull/3279).
