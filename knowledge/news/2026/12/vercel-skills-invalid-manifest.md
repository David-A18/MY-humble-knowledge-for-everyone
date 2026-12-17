---
type: News Brief
title: Vercel Skills sync stops on invalid package manifests
description: Vercel Skills 1.11.0 stops sync before reconciliation when the root package manifest cannot be read or parsed.
tags: [news, ai-tools, agent-skills, open-source]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-14
stale_after: 2027-03-14
sources:
  - id: skills-111-release
    title: Vercel Skills 1.11.0 release notes
    resource: https://github.com/vercel-labs/skills/releases/tag/v1.11.0
  - id: skills-manifest-fix
    title: Vercel Skills sync manifest fix and regression results
    resource: https://github.com/vercel-labs/skills/pull/3041
---

# Vercel Skills sync stops on invalid package manifests

## What happened

Vercel Labs released Skills 1.11.0 on 14 December 2026. In this release,
`skills sync` stops before reconciling installed skills if it cannot read
or parse the root `package.json`. The CLI reports
`SKILLS_INVALID_ROOT_PACKAGE_JSON` with the manifest path and the reason
for the failure.[^skills-111-release][^skills-manifest-fix]

## Why it matters

In the upstream regression test, the earlier implementation treated a
truncated manifest as an empty result and removed an installed skill and
its lock entry. The fixed build exited with status 1 and preserved the
installed skill, lockfile, and managed Git ignore entries in that
test.[^skills-manifest-fix]

## What to check

If a CI job reports this error after updating, inspect the root manifest
path and parse error in the log. Correct the manifest before retrying
sync. Verify that the job reports a failed sync as a failed step, since
the upstream regression expects a nonzero exit.[^skills-manifest-fix]

## Related links

- [Vercel Skills promotes install and sync commands](vercel-skills-install-and-sync.md)
- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^skills-111-release]: [Vercel Skills 1.11.0 release notes](https://github.com/vercel-labs/skills/releases/tag/v1.11.0)
[^skills-manifest-fix]: [Vercel Skills sync manifest fix and regression results](https://github.com/vercel-labs/skills/pull/3041)
