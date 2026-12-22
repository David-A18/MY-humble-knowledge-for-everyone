# Git troubleshooting

Status: Draft

Recovery procedures and diagnostic workflows for common Git failure modes. This
section currently prioritizes safe undo and recovery.

## Articles

| Article | Purpose |
| --- | --- |
| [Undo and recovery](undo-and-recovery.md) | Safely inspect, undo, and recover local Git changes, staged changes, pushed commits, local resets, lost and deleted branch tips, and untracked cleanup. |
| [Find a regression with Git bisect](find-a-regression-with-bisect.md) | Identify the first failing commit in a separate worktree. |
| [Recover commits from a detached HEAD](recover-detached-head.md) | Preserve a detached commit before or after switching branches. |
| [Diagnose a rejected Git push](diagnose-rejected-push.md) | Compare branch histories and interpret push rejections. |
| [Resolve a Git merge conflict](resolve-merge-conflict.md) | Inspect conflict versions, stage a resolution, or abort the merge. |
| [Reuse a Git conflict resolution with rerere](reuse-git-conflict-resolutions.md) | Record and review a resolution for recurring conflicts. |
| [Recover missing files in a Git sparse checkout](recover-missing-sparse-checkout-files.md) | Check whether sparse rules exclude a committed path. |

## Expected future content

- Add submodule recovery guidance when there is enough
  evidence for a focused guide.

[Back to Git index](../index.md) | [Back to root index](../../../README.md)
