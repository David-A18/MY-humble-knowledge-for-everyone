---
type: How-to Guide
title: Review a rebased branch with Git range-diff
description: Compare two revisions of a patch series and investigate changes to individual commits.
tags: [git, rebase, code-review]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: range-diff
    resource: https://git-scm.com/docs/git-range-diff
    title: Git range-diff manual
  - id: revisions
    resource: https://git-scm.com/docs/gitrevisions
    title: Git revision and range syntax
---

# Review a rebased branch with Git range-diff

Use `git range-diff` to review what changed in a patch series after a
rebase or a round of review. Git pairs commits by comparing their patch
content and metadata. A commit's ID can change even when its patch matches.[^range-diff]

## Compare the old and new ranges

Suppose `topic-v1` preserves the old tip of a two-commit topic branch,
`topic` is the revised tip, and `main` is the new base. Preserve the old tip
with `git branch topic-v1` while the original topic is checked out, then
compare the two ranges after the rebase.[^range-diff][^revisions]

```bash
git range-diff --no-color topic-v1~2..topic-v1 main..topic
```

The first range selects the two original commits. The second selects
commits reachable from the revised topic and excluded from the new base.
Use the actual base of each revision if it differs from this example.[^revisions]

| Marker | What to review |
| --- | --- |
| `=` | Git paired the commits with no patch-series change to report. |
| `!` | Git paired the commits and shows the differences below the row. |
| `<` or `>` | The commit appears only in the old or new side of the comparison. Review possible rewrites before concluding that a change was dropped or added. |

The markers describe Git's pairing. They are designed for human review and
may change across Git versions.[^range-diff]

## Investigate an unmatched pair

In a local Git 2.55.0 rehearsal, one rebased commit kept the same patch and
showed `=`. The other changed the only line of a new file and appeared as
separate `<` and `>` rows at the default matching cost. A higher creation
factor paired the revised commit and showed its edit under `!`.[^range-diff]

```bash
git range-diff --no-color --creation-factor=100 topic-v1~2..topic-v1 main..topic
```

Inspect the patches yourself if a match looks surprising. The default
comparison excludes merge commits. Review merge changes separately when
they matter to the branch.[^range-diff]

## Related links

- [Git commands](index.md)
- [Advanced Git commands](advanced-commands.md)
- [Git](../index.md)
- [Knowledge home](../../index.md)

[^range-diff]: [Git range-diff manual](https://git-scm.com/docs/git-range-diff)
[^revisions]: [Git revision and range syntax](https://git-scm.com/docs/gitrevisions)
