---
type: How-to Guide
title: Reuse a Git conflict resolution with rerere
description: Record a merge conflict resolution and review it when the same conflict recurs.
tags: [git, merge, troubleshooting]
status: draft
audience: Developers maintaining branches with recurring merge conflicts
maintainer: unassigned
sources:
  - id: rerere
    title: Git rerere command reference
    resource: https://git-scm.com/docs/git-rerere
  - id: merge
    title: Git merge command reference
    resource: https://git-scm.com/docs/git-merge
---

# Reuse a Git conflict resolution with rerere

Use `git rerere` when you keep resolving the same textual conflict.
Git records the conflict and your resolution, then tries to reuse it
when a matching conflict recurs.[^rerere]

## Record a resolution

Start with a clean checkout. Enable recording in the current repository,
then start the merge. Replace `topic` with the branch you intend to
merge.[^rerere][^merge]

```bash
git config --local rerere.enabled true
git merge --no-rerere-autoupdate topic
```

What it does: enables recording in this repository and keeps automatic
staging disabled for this merge. On the first conflict, resolve the file,
stage it, and finish the merge as described in
[Resolve a Git merge conflict](resolve-merge-conflict.md). Git records
the resolved result when you commit.[^rerere][^merge]

## Review a reused resolution

When the same conflict recurs, repeat the merge with
`--no-rerere-autoupdate`. If Git reports that it reused a resolution,
inspect the updated file and compare it with the conflict
versions.[^rerere][^merge]

```bash
git status --short
git diff -- sample.txt
```

What it does: confirms the unresolved index state and shows changes for
the affected path. Replace `sample.txt` with your conflicted file. With
automatic staging disabled, the path can still show `UU` even though
the file contains a reused resolution. Check the result against the
current branches and run the relevant tests before staging the file and
continuing the merge.[^rerere][^merge]

If the reused resolution is wrong, run `git rerere forget -- sample.txt`
while that conflict is current, then resolve the file manually. This
forgets the recorded resolution for the path's current conflict so you
can record a corrected one.[^rerere]

## Evidence and limits

Git 2.55.0 on Windows reused a resolution in a disposable repository
when two branches at the same commit merged the same topic. The reused
file contained the expected text and the index remained unmerged until
the file was staged. The rehearsal covered a textual merge conflict.

## Related links

- [Resolve a Git merge conflict](resolve-merge-conflict.md)
- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^rerere]: [Git rerere command reference](https://git-scm.com/docs/git-rerere)
[^merge]: [Git merge command reference](https://git-scm.com/docs/git-merge)
