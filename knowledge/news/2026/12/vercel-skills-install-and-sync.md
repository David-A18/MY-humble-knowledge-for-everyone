---
type: News Brief
title: Vercel Skills promotes install and sync commands
description: Vercel Skills 1.10.0 promotes install and sync while keeping the experimental command names as aliases.
tags: [news, ai-tools, agent-skills, open-source]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-02
stale_after: 2027-03-02
sources:
  - id: skills-release
    title: Vercel Skills 1.10.0 release notes
    resource: https://github.com/vercel-labs/skills/releases/tag/v1.10.0
  - id: skills-commands
    title: Upstream command promotion
    resource: https://github.com/vercel-labs/skills/pull/2714
---

# Vercel Skills promotes install and sync commands

## What happened

Vercel Labs released Skills 1.10.0 on 2 December 2026. The CLI now
lists `install` and `sync` as regular commands and still accepts
`experimental_install` and `experimental_sync` as
aliases.[^skills-release][^skills-commands]

## Why it matters

Existing scripts can keep using the old names on 1.10.0. In new
documentation, use `install` for restoring skills from
`skills-lock.json` and `sync` for discovering skills from
`node_modules`.[^skills-commands]

## What to do

Check the CLI version pinned by your project before renaming commands in
CI. If the project uses 1.10.0, try the new spelling in a disposable
checkout with a reviewed set of skills and compare the results with the
existing workflow.[^skills-release][^skills-commands]

## Related links

- [Frozen sync fix in 1.9.1](../11/vercel-skills-frozen-sync.md)
- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^skills-release]: [Vercel Skills 1.10.0 release notes](https://github.com/vercel-labs/skills/releases/tag/v1.10.0)
[^skills-commands]: [Upstream command promotion](https://github.com/vercel-labs/skills/pull/2714)
