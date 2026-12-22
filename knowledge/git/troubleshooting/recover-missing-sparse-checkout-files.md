---
type: Troubleshooting Guide
title: Recover missing files in a Git sparse checkout
description: Check whether committed files are outside the sparse working tree and restore access by expanding the selected directories.
tags: [git, troubleshooting, sparse-checkout]
status: draft
audience: Developers troubleshooting sparse Git working trees
maintainer: unassigned
sources:
  - id: sparse-checkout
    title: Git sparse-checkout reference
    resource: https://git-scm.com/docs/git-sparse-checkout
  - id: ls-tree
    title: Git ls-tree reference
    resource: https://git-scm.com/docs/git-ls-tree
---

# Recover missing files in a Git sparse checkout

If a tracked directory appears to be missing, check whether it exists
in the checked-out commit and whether the sparse rules include it.
Sparse checkout limits which tracked paths Git populates in the working
tree.[^sparse-checkout][^ls-tree]

```bash
git status --short --branch
git ls-tree -r --name-only HEAD -- src
git sparse-checkout list
```

If `ls-tree` returns the expected path and the cone-mode selection excludes
its directory, add that directory while preserving the existing sparse
selection.[^sparse-checkout][^ls-tree]

```bash
git sparse-checkout add src
git sparse-checkout list
git status --short
```

If the path is absent from `HEAD`, confirm the branch and path before
changing the sparse rules. To return to a full working tree, run
`git sparse-checkout disable` after reviewing local changes and available
disk space.[^ls-tree][^sparse-checkout]

## Verification

A disposable cone-mode checkout with Git 2.55.0 on Windows hid
`src/example.txt` while the file stayed visible in `HEAD`. Adding
`src` restored the file and left the working tree clean.

## Related links

- [Undo and recovery](undo-and-recovery.md)
- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^sparse-checkout]: [Git sparse-checkout reference](https://git-scm.com/docs/git-sparse-checkout).
[^ls-tree]: [Git ls-tree reference](https://git-scm.com/docs/git-ls-tree).
