---
type: News Brief
title: Claude Code adds REVIEW.md support to local code reviews
description: Claude Code 2.1.333 lets local code reviews follow repository guidance from a root REVIEW.md on the default branch.
tags: [news, ai-tools, coding-agents, code-review]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-01
stale_after: 2027-03-01
sources:
  - id: claude-release
    title: Claude Code v2.1.333 release notes
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.333
  - id: claude-folder-review
    title: Claude Code v2.1.334 release notes
    resource: https://github.com/anthropics/claude-code/releases/tag/v2.1.334
---

# Claude Code adds REVIEW.md support to local code reviews

## What happened

Anthropic added `REVIEW.md` support to `/code-review` in Claude Code
v2.1.333. The release notes specify that local reviews follow the file
at the repository root on the default branch.[^claude-release]

On 1 December, Anthropic released v2.1.334. It extends local reviews
to follow folder-level `REVIEW.md` files in directories above a committed
change.[^claude-folder-review]

## Why it matters

Teams can store local review guidance in the repository. When checking
which guidance a review used, inspect the default branch's copy of
`REVIEW.md`, especially when the branch under review has a proposed edit
to that file.[^claude-release]

## What to do

Try the feature in a disposable repository. Put one concrete review
criterion in the default branch's root `REVIEW.md` and check whether
a local review of a sample change applies it.[^claude-release]

On v2.1.334, add a separate criterion in a folder's `REVIEW.md` and
make a sample commit below that folder. Review the commit and check which
guidance the review uses.[^claude-folder-review]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^claude-release]: [Claude Code v2.1.333 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.333)
[^claude-folder-review]: [Claude Code v2.1.334 release notes](https://github.com/anthropics/claude-code/releases/tag/v2.1.334)
