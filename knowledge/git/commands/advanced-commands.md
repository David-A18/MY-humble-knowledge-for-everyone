---
type: "How-to Guide"
title: "Advanced Git commands"
description: "Use this page for professional Git commands that are powerful, useful, and easier to misuse than daily commands."
tags: [git, advanced-commands]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: git-rebase
    title: git rebase
    resource: https://git-scm.com/docs/git-rebase
  - id: git-range-diff
    title: git range-diff
    resource: https://git-scm.com/docs/git-range-diff
  - id: git-cherry-pick
    title: git cherry-pick
    resource: https://git-scm.com/docs/git-cherry-pick
  - id: git-push
    title: git push
    resource: https://git-scm.com/docs/git-push
  - id: git-bisect
    title: git bisect
    resource: https://git-scm.com/docs/git-bisect
  - id: git-blame
    title: git blame
    resource: https://git-scm.com/docs/git-blame
  - id: git-grep
    title: git grep
    resource: https://git-scm.com/docs/git-grep
  - id: git-rerere
    title: git rerere
    resource: https://git-scm.com/docs/git-rerere
  - id: git-apply
    title: git apply
    resource: https://git-scm.com/docs/git-apply
  - id: git-am
    title: git am
    resource: https://git-scm.com/docs/git-am
  - id: git-format-patch
    title: git format-patch
    resource: https://git-scm.com/docs/git-format-patch
  - id: git-send-email
    title: git send-email
    resource: https://git-scm.com/docs/git-send-email
  - id: git-worktree
    title: git worktree
    resource: https://git-scm.com/docs/git-worktree
  - id: git-sparse-checkout
    title: git sparse-checkout
    resource: https://git-scm.com/docs/git-sparse-checkout
  - id: git-submodule
    title: git submodule
    resource: https://git-scm.com/docs/git-submodule
  - id: git-bundle
    title: git bundle
    resource: https://git-scm.com/docs/git-bundle
  - id: git-archive
    title: git archive
    resource: https://git-scm.com/docs/git-archive
  - id: git-notes
    title: git notes
    resource: https://git-scm.com/docs/git-notes
  - id: git-cat-file
    title: git cat-file
    resource: https://git-scm.com/docs/git-cat-file
  - id: git-ls-tree
    title: git ls-tree
    resource: https://git-scm.com/docs/git-ls-tree
  - id: git-merge-base
    title: git merge-base
    resource: https://git-scm.com/docs/git-merge-base
  - id: git-rev-list
    title: git rev-list
    resource: https://git-scm.com/docs/git-rev-list
  - id: git-rev-parse
    title: git rev-parse
    resource: https://git-scm.com/docs/git-rev-parse
  - id: git-for-each-ref
    title: git for-each-ref
    resource: https://git-scm.com/docs/git-for-each-ref
  - id: git-update-index
    title: git update-index
    resource: https://git-scm.com/docs/git-update-index
  - id: git-fsck
    title: git fsck
    resource: https://git-scm.com/docs/git-fsck
  - id: git-gc
    title: git gc
    resource: https://git-scm.com/docs/git-gc
  - id: git-maintenance
    title: git maintenance
    resource: https://git-scm.com/docs/git-maintenance
  - id: git-filter-branch
    title: git filter-branch
    resource: https://git-scm.com/docs/git-filter-branch
  - id: git-config
    title: git config
    resource: https://git-scm.com/docs/git-config
  - id: git-revert
    title: git revert
    resource: https://git-scm.com/docs/git-revert
---

# Advanced Git commands

## Purpose

Use this page for professional Git commands that are powerful, useful, and easier to misuse than daily commands.

> [!WARNING]
> Advanced Git commands often rewrite history, change many files, or operate on repository internals. Inspect first, save work, and avoid rewriting commits that other people may have based work on.

## History editing and review

| Task | Command | When to use it |
| --- | --- | --- |
| Rebase local branch | `git rebase <base>` | Keeping local feature commits on top of a newer base. [^git-rebase] |
| Edit commit series | `git rebase -i <base>` | Squashing, rewording, reordering, or dropping local commits before review. [^git-rebase] |
| Compare two versions of a branch | `git range-diff <old> <new>` | After rebasing or revising a patch series. [^git-range-diff] |
| Apply one commit elsewhere | `git cherry-pick <commit>` | Backporting or moving a specific commit to another branch. [^git-cherry-pick] |
| Force push with lease | `git push --force-with-lease` | Updating a remote branch after an agreed history rewrite. [^git-push] |

### Rebase local work

```bash
git rebase origin/main
git rebase -i origin/main
```

What it does: replays local commits on top of another base. Interactive rebase lets you reword, squash, reorder, or drop commits. Do not rebase shared commits that others may have based work on.

### Compare rewritten history

```bash
git range-diff origin/main..v1 origin/main..v2
```

What it does: compares two versions of a commit series by patch identity, which makes it useful after rebasing or revising a branch.

### Move one commit

```bash
git cherry-pick abc1234
```

What it does: applies the changes from an existing commit as a new commit on the current branch.

### Push rewritten history with an explicit lease

For an agreed feature-branch rewrite, fetch and inspect the remote tip.
Record the commit ID you are willing to replace before rewriting your
local commits.[^git-push]

```bash
git fetch origin
git log -1 --oneline origin/feature/login
git rev-parse origin/feature/login
```

Substitute the recorded commit ID for `EXPECTED_OID` after the rewrite:

```bash
git push --force-with-lease=refs/heads/feature/login:EXPECTED_OID \
  origin HEAD:refs/heads/feature/login
```

The push fails if the remote branch tip has changed. A background fetch
can update your local tracking ref, but the explicit lease still uses the
commit you recorded. If the lease fails, inspect the new remote commits
before deciding whether to retry.[^git-push]

In a disposable test with Git 2.55.0 on Windows, the push succeeded when
the remote matched the recorded commit. After a second clone pushed a
different commit and the first clone fetched it, the old lease was
rejected and the second clone's commit remained on the remote.

## Debug and search history

| Task | Command | When to use it |
| --- | --- | --- |
| Find the commit that introduced a bug | `git bisect` | A regression exists and you know a good and bad commit. [^git-bisect] |
| Show line history | `git blame <path>` | Investigating why a line exists. [^git-blame] |
| Search tracked content | `git grep <pattern>` | Searching repository files tracked by Git. [^git-grep] |
| Reuse recorded conflict resolutions | `git rerere` | Repeated rebases or long-running branches hit the same conflicts. [^git-rerere] |

### Find a regression

```bash
git bisect start
git bisect bad
git bisect good v1.2.0
```

What it does: binary-searches history until Git finds the first bad commit. Finish with `git bisect reset`.

### Search and inspect history

```bash
git blame src/app.js
git grep "TODO"
```

What it does: `git blame` shows the last commit that changed each line. `git grep` searches tracked files at the current revision.

### Reuse conflict resolutions

```bash
git config rerere.enabled true
git rerere status
```

What it does: records and reapplies previous conflict resolutions.[^git-config][^git-rerere] Review auto-applied resolutions before committing.

## Patch, archive, and multi-worktree workflows

| Task | Command | When to use it |
| --- | --- | --- |
| Apply a patch file | `git apply <patch>` | Applying a raw patch without creating a commit automatically. [^git-apply] |
| Import mailbox patches | `git am` | Email-based patch workflows. [^git-am] |
| Create patch files | `git format-patch <base>` | Sending a branch as patch files. [^git-format-patch] |
| Send patches by email | `git send-email` | Mailing-list projects that accept patches by email. [^git-send-email] |
| Maintain several working trees | `git worktree` | Working on multiple branches without stashing. [^git-worktree] |
| Limit checkout to selected paths | `git sparse-checkout` | Large repositories where you need only part of the tree. [^git-sparse-checkout] |
| Manage nested repositories | `git submodule` | Repository depends on another repository at a fixed commit. [^git-submodule] |
| Create repository bundle | `git bundle` | Offline transfer or backup of refs and objects. [^git-bundle] |
| Export a tree archive | `git archive` | Creating source archives without `.git` metadata. [^git-archive] |
| Add notes to objects | `git notes` | Adding metadata without changing commits. [^git-notes] |

### Apply or create patches

```bash
git apply --check fix.patch && git apply fix.patch
git format-patch origin/main
```

What it does: checks a patch, applies it to the working tree, or creates one patch file per commit.

### Email patch workflow

```bash
git am -3 patches/*.patch
git send-email *.patch
```

What it does: imports patches as commits or sends patch files through email. This is common in mailing-list projects, not most pull-request workflows.

### Work with separate trees

```bash
git worktree add ../repo-hotfix hotfix
git sparse-checkout set docs src
git submodule update --init --recursive
```

What it does: creates another working directory, narrows a checkout to selected paths, or initializes nested repositories.

### Package repository content

```bash
git bundle create backup.bundle --all
git archive --format=zip --output=release.zip HEAD
git notes add -m "Reviewed by security"
```

What it does: creates an offline repository bundle, exports tracked files without `.git` metadata, or attaches notes to objects without changing commits.

## Plumbing and maintenance

| Task | Command | When to use it |
| --- | --- | --- |
| Inspect objects | `git cat-file` | Learning or scripting against Git object data. [^git-cat-file] |
| Inspect tree contents | `git ls-tree` | Listing files in a commit or tree. [^git-ls-tree] |
| Compute merge base | `git merge-base <a> <b>` | Scripting comparisons or understanding branch divergence. [^git-merge-base] |
| List commits programmatically | `git rev-list <range>` | Scripts need commit IDs or counts. [^git-rev-list] |
| Parse revisions safely | `git rev-parse <rev>` | Scripts need canonical object IDs or repository paths. [^git-rev-parse] |
| List refs with formatting | `git for-each-ref` | Scripts need branch or tag metadata. [^git-for-each-ref] |
| Update index metadata | `git update-index` | Advanced index changes such as file mode updates. [^git-update-index] |
| Validate repository objects | `git fsck` | Diagnosing corruption or missing objects. [^git-fsck] |
| Run cleanup and optimization | `git gc` | After heavy repository maintenance when you understand object reachability. [^git-gc] |
| Run background-style maintenance | `git maintenance` | Routine performance maintenance. [^git-maintenance] |
| Rewrite history with old tool | `git filter-branch` | Legacy scripts that still use it. [^git-filter-branch] |

### Inspect Git internals

```bash
git cat-file -p HEAD^{tree}
git ls-tree -r --name-only HEAD
git merge-base main feature/login
```

What it does: prints object content, lists tree entries, and finds the best common ancestor between branches.

### Script with revisions and refs

```bash
git rev-list --count origin/main..HEAD
git rev-parse --show-toplevel
git for-each-ref --format="%(refname:short)" refs/heads
```

What it does: counts commits, prints repository metadata, and formats refs for scripts.

### Maintain repository data

```bash
git update-index --chmod=+x script.sh
git fsck --full
git maintenance run
git gc
```

What it does: updates index metadata, verifies object integrity, and runs repository optimization tasks.

### Legacy history rewrite

```bash
git filter-branch --tree-filter "rm -f secret.txt" HEAD
```

What it does: rewrites many commits with a legacy tool. Prefer modern tools such as `git filter-repo` when available, and never rewrite shared history without coordination.

## Advanced safety rules

- Rebase private commits freely; coordinate before rewriting shared history.
- Use `git revert` for public mistakes.[^git-revert]
- Prefer `git push --force-with-lease` over `git push --force` when a force push is approved.
- Treat plumbing commands as building blocks for scripts and diagnostics, not normal daily workflow.

## Related links

- [Git reference documentation](https://git-scm.com/docs)
- [Pro Git: Rebasing](https://git-scm.com/book/en/v2/Git-Branching-Rebasing)
- [gitworkflows documentation](https://git-scm.com/docs/gitworkflows)
- [Back to Git commands](index.md)
- [Back to Git index](../index.md)
- [Back to root index](../../../README.md)

[^git-rebase]: [git rebase](https://git-scm.com/docs/git-rebase).
[^git-range-diff]: [git range-diff](https://git-scm.com/docs/git-range-diff).
[^git-cherry-pick]: [git cherry-pick](https://git-scm.com/docs/git-cherry-pick).
[^git-push]: [git push](https://git-scm.com/docs/git-push).
[^git-bisect]: [git bisect](https://git-scm.com/docs/git-bisect).
[^git-blame]: [git blame](https://git-scm.com/docs/git-blame).
[^git-grep]: [git grep](https://git-scm.com/docs/git-grep).
[^git-rerere]: [git rerere](https://git-scm.com/docs/git-rerere).
[^git-apply]: [git apply](https://git-scm.com/docs/git-apply).
[^git-am]: [git am](https://git-scm.com/docs/git-am).
[^git-format-patch]: [git format-patch](https://git-scm.com/docs/git-format-patch).
[^git-send-email]: [git send-email](https://git-scm.com/docs/git-send-email).
[^git-worktree]: [git worktree](https://git-scm.com/docs/git-worktree).
[^git-sparse-checkout]: [git sparse-checkout](https://git-scm.com/docs/git-sparse-checkout).
[^git-submodule]: [git submodule](https://git-scm.com/docs/git-submodule).
[^git-bundle]: [git bundle](https://git-scm.com/docs/git-bundle).
[^git-archive]: [git archive](https://git-scm.com/docs/git-archive).
[^git-notes]: [git notes](https://git-scm.com/docs/git-notes).
[^git-cat-file]: [git cat-file](https://git-scm.com/docs/git-cat-file).
[^git-ls-tree]: [git ls-tree](https://git-scm.com/docs/git-ls-tree).
[^git-merge-base]: [git merge-base](https://git-scm.com/docs/git-merge-base).
[^git-rev-list]: [git rev-list](https://git-scm.com/docs/git-rev-list).
[^git-rev-parse]: [git rev-parse](https://git-scm.com/docs/git-rev-parse).
[^git-for-each-ref]: [git for-each-ref](https://git-scm.com/docs/git-for-each-ref).
[^git-update-index]: [git update-index](https://git-scm.com/docs/git-update-index).
[^git-fsck]: [git fsck](https://git-scm.com/docs/git-fsck).
[^git-gc]: [git gc](https://git-scm.com/docs/git-gc).
[^git-maintenance]: [git maintenance](https://git-scm.com/docs/git-maintenance).
[^git-filter-branch]: [git filter-branch](https://git-scm.com/docs/git-filter-branch).
[^git-config]: [git config](https://git-scm.com/docs/git-config).
[^git-revert]: [git revert](https://git-scm.com/docs/git-revert).
