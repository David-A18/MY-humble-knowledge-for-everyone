---
type: Troubleshooting Guide
title: Recover commits from a detached HEAD
description: Save commits made outside a branch, including after switching away.
tags: [git, troubleshooting, recovery]
status: draft
audience: Developers recovering local Git commits
maintainer: unassigned
sources:
  - id: detached-head
    title: Git detached HEAD behavior
    resource: https://git-scm.com/docs/git-checkout#_detached_head
  - id: switch
    title: git switch
    resource: https://git-scm.com/docs/git-switch
  - id: branch
    title: git branch
    resource: https://git-scm.com/docs/git-branch
  - id: reflog
    title: git reflog
    resource: https://git-scm.com/docs/git-reflog
---

# Recover commits from a detached HEAD

A detached `HEAD` points directly to a commit. This is useful for inspecting
an older revision. If you commit in this state, `HEAD` advances and your
original branch stays at its previous tip. Create a branch for any commits
you want to keep before switching away.[^detached-head]

## If you are still detached

Run `git status --short --branch` and `git log -1 --oneline` to identify
your current position. If the status shows a detached HEAD and the log
shows the commit you want to keep, run the following with an unused branch
name.[^detached-head][^switch]

```bash
git switch -c recovery/current
```

What it does: creates the recovery branch at your current commit and
attaches `HEAD` to that branch. Check that the branch name now appears in
status and that the log still shows the same commit.[^switch]

## If you already switched away

```bash
git reflog show HEAD
```

What it does: lists recent local positions of `HEAD`. Find the commit
message from your experiment before the switch entry and copy its commit ID.
If you made several commits, choose the last one you want to keep so the
branch also reaches its ancestors.[^detached-head][^reflog]

Inspect the candidate with `git show --stat abc1234` before creating the
branch. Substitute the ID from your reflog for `abc1234`.[^detached-head]

```bash
git branch recovery/experiment abc1234
git log -1 --oneline recovery/experiment
```

What it does: records the commit on a new branch while leaving your current
checkout in place. The log should show the commit you selected.[^branch]

If the commit is missing, check the original clone and worktree where you
made it. Reflogs record local history and entries can expire. Check another
clone or a backup if someone already saved the commit there.[^reflog]

## Evidence and limits

Git 2.55.0 on Windows reproduced both recovery paths in a temporary local
repository. Attaching a new branch preserved the detached commit without
moving the original branch. After switching away from a second experiment,
the HEAD reflog exposed the commit ID and creating a branch preserved it
without switching branches.

## Related links

- [Undo and recovery](undo-and-recovery.md)
- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^detached-head]: [Git detached HEAD behavior](https://git-scm.com/docs/git-checkout#_detached_head)
[^switch]: [git switch](https://git-scm.com/docs/git-switch)
[^branch]: [git branch](https://git-scm.com/docs/git-branch)
[^reflog]: [git reflog](https://git-scm.com/docs/git-reflog)
