---
type: Troubleshooting Guide
title: Resolve a Git merge conflict
description: Inspect both sides of a merge conflict, verify the resolution, or abort the merge.
tags: [git, troubleshooting, merge]
status: draft
audience: Developers resolving a conflicted Git merge
maintainer: unassigned
sources:
  - id: merge
    title: Git merge documentation
    resource: https://git-scm.com/docs/git-merge#_how_to_resolve_conflicts
  - id: merge-options
    title: Git merge options
    resource: https://git-scm.com/docs/git-merge#_options
---

# Resolve a Git merge conflict

Run `git status` first. Use this procedure when Git reports a merge in
progress with unmerged paths. Git provides separate continuation and abort
commands for other operations.[^merge]

## Inspect the conflict

For a file both branches edited, replace `mode.txt` with the conflicted path.

```bash
git show :1:mode.txt
git show :2:mode.txt
git show :3:mode.txt
```

What it does: displays the common ancestor, the current branch's version,
and the incoming version, in that order. Compare all three to understand what
each branch changed before choosing the final content.[^merge]

## Stage and finish the merge

Edit the file to its intended final content and remove any conflict markers.
Repeat for each conflicted path. Review the staged changes and run the
relevant project tests before finishing the merge.[^merge]

```bash
git add -- mode.txt
git status
git diff --cached
```

What it does: stages the resolution and shows the remaining merge state and
staged changes. Once all conflicts are resolved and the staged changes are
ready, run `git merge --continue` to commit the merge.[^merge]

## Abort the merge

> [!WARNING]
> Save any conflict-resolution edits you want to keep before running
> `git merge --abort`. Git may be unable to reconstruct changes that were
> present before the merge, especially if you edited them after it began.[^merge-options]

Use `git merge --abort` to attempt to return to the pre-merge state. Check
`git status` and inspect any edits you expected to keep.[^merge-options]

## Evidence and limits

With Git 2.55.0 on Windows, two branches changed the same line in a temporary
repository. All three index versions matched their expected content. Abort
restored the clean pre-merge checkout. Repeating the merge and staging a
resolution produced a two-parent commit containing the intended content.
This fixture covered a text conflict with both sides modifying one file.

## Related links

- [Undo and recovery](undo-and-recovery.md)
- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^merge]: [Git merge conflict resolution](https://git-scm.com/docs/git-merge#_how_to_resolve_conflicts)
[^merge-options]: [Git merge options](https://git-scm.com/docs/git-merge#_options)
