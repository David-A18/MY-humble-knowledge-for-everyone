# Git troubleshooting

Status: Draft

Recovery procedures and diagnostic workflows for common Git failure modes. This
section currently prioritizes safe undo and recovery. Conflict handling,
deleted branch recovery, and failed push diagnostics remain
planned focused guides.

## Articles

| Article | Purpose |
| --- | --- |
| [Undo and recovery](undo-and-recovery.md) | Safely inspect, undo, and recover local Git changes, staged changes, pushed commits, local resets, lost branch tips, and untracked cleanup. |
| [Find a regression with Git bisect](find-a-regression-with-bisect.md) | Identify the first failing commit in a separate worktree. |
| [Recover commits from a detached HEAD](recover-detached-head.md) | Preserve a detached commit before or after switching branches. |

## Expected future content

- Resolve merge conflicts.
- Recover deleted branches.
- Diagnose failed pushes.
- Add sparse-checkout and submodule recovery guidance when there is enough
  evidence for a focused guide.

[Back to Git index](../index.md) | [Back to root index](../../../README.md)
