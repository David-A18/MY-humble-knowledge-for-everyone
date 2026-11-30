---
type: News Brief
title: Vercel Skills fixes frozen sync to use locked commits
description: Skills CLI 1.9.1 restores remote skills from the commits recorded in the project lockfile during frozen sync.
tags: [news, ai-tools, agent-skills, open-source]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-11-30
stale_after: 2027-02-28
sources:
  - id: skills-release
    title: Vercel Skills 1.9.1 release notes
    resource: https://github.com/vercel-labs/skills/releases/tag/v1.9.1
  - id: frozen-sync
    title: Upstream frozen lockfile sync fix
    resource: https://github.com/vercel-labs/skills/pull/2776
---

# Vercel Skills fixes frozen sync to use locked commits

## What happened

Vercel Labs released Skills CLI 1.9.1 on 27 November 2026. The release
fixes `experimental_sync --frozen-lockfile` so it fetches remote skills
at their recorded commits even after the upstream branch tip
moves.[^skills-release][^frozen-sync]

## Why it matters

Teams using frozen sync can restore the same skill revision in a clean
checkout when the lockfile contains a commit pin. If the pinned commit
is no longer available upstream, the download can fail. A pin identifies
the revision to restore. Review the skill's contents before using
it.[^frozen-sync]

## What to do

Check that your lockfile includes a commit for the remote skill you
expect to restore. Test frozen sync from a clean checkout with a reviewed
skill and compare the restored files with that commit. The upstream PR
describes tests for a moved branch tip and skills pinned to different
commits in the same repository.[^frozen-sync]

## Related links

- [November 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^skills-release]: [Vercel Skills 1.9.1 release notes](https://github.com/vercel-labs/skills/releases/tag/v1.9.1)
[^frozen-sync]: [Upstream frozen lockfile sync fix](https://github.com/vercel-labs/skills/pull/2776)
