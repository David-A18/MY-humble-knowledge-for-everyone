---
type: Troubleshooting Guide
title: Restore the commit pinned by a Git submodule
description: Diagnose a missing or mismatched submodule checkout and restore the commit recorded in the parent index.
tags: [git, troubleshooting, submodules]
status: draft
audience: Developers troubleshooting Git submodules
maintainer: unassigned
sources:
  - id: git-submodule
    title: Git submodule command reference
    resource: https://git-scm.com/docs/git-submodule
---

# Restore the commit pinned by a Git submodule

Run these checks from the parent repository. Replace `vendor/tool` with
the submodule path. The cached form shows the commit recorded in the
parent index.[^git-submodule]

```bash
git submodule status -- vendor/tool
git submodule status --cached -- vendor/tool
```

| Prefix | Meaning |
| --- | --- |
| `-` | The submodule is uninitialized. |
| `+` | The checkout differs from the commit in the parent index. |
| `U` | The parent index has a submodule merge conflict. Resolve it before updating. |

Source references: [^git-submodule]

> [!IMPORTANT]
> In an initialized submodule, run `git -C vendor/tool status --short --branch`
> first. Save edits and preserve any detached commits you want to keep on a
> branch before switching the checkout.[^git-submodule]

After checking the submodule URL in `.gitmodules` and confirming the
parent's intended pin, initialize or restore just that path.[^git-submodule]

```bash
git submodule update --init --checkout -- vendor/tool
git submodule status -- vendor/tool
```

Expect a leading space and the recorded commit. A detached HEAD is expected
with `--checkout`. If Git cannot fetch the recorded commit, confirm that you
can access the configured remote and that it contains the commit. The
`--remote` option selects an upstream branch commit for a different
workflow.[^git-submodule]

## Verification

A disposable Git 2.55.0 fixture on Windows reproduced both the uninitialized
and mismatched statuses. The same update command restored the recorded
commit in both cases, even though the submodule remote contained a newer
commit.

## Related links

- [Recover commits from a detached HEAD](recover-detached-head.md)
- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^git-submodule]: [Git submodule command reference](https://git-scm.com/docs/git-submodule).
