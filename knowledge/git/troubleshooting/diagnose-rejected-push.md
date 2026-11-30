---
type: Troubleshooting Guide
title: Diagnose a rejected Git push
description: Compare local and remote branch history before retrying a push.
tags: [git, troubleshooting, push]
status: draft
audience: Developers troubleshooting Git pushes
maintainer: unassigned
sources:
  - id: push
    resource: https://git-scm.com/docs/git-push
    title: git push reference
  - id: fetch
    resource: https://git-scm.com/docs/git-fetch
    title: git fetch reference
  - id: log
    resource: https://git-scm.com/docs/git-log
    title: git log reference
---

# Diagnose a rejected Git push

A non-fast-forward rejection means the remote branch tip is outside the
history of the commit you tried to push. Git blocks the update by default
because replacing the tip could remove commits from that branch.[^push]

## Compare the intended branches

Replace `origin` and `topic` with the remote and branch named in the
push output. Run these commands from the local branch you intended to
push. Continue to the log only after fetch succeeds and the remote branch
appears in its output or you have confirmed it still exists.[^fetch]

```bash
git fetch origin
git log --left-right --oneline HEAD...origin/topic
```

What it does: refreshes remote-tracking refs according to the fetch
configuration, then shows commits exclusive to each side. A leading
`<` marks a local-only commit and `>` marks a remote-only commit.[^fetch][^log]

- If only `>` appears, your branch is behind. Confirm the target and
  fast-forward your local branch to it.[^push]
- If both markers appear, the branches diverged. Merge the remote history
  or rebase your unpublished work onto it according to your team's
  workflow, then retry a normal push.[^push]
- If only `<` appears or the log is empty, check the actual push
  destination. The remote may also have advanced again since fetch.[^push]

## Read the rejection reason

If the output says `remote rejected`, read the server's reason. A
server hook or repository setting can refuse an otherwise valid update.
Resolve the stated requirement or ask the repository maintainer to
confirm the permitted workflow. For `remote failure`, check the remote
branch before retrying because Git did not receive confirmation.[^push]

## Related links

- [Git troubleshooting](index.md)
- [Git index](../index.md)
- [Repository home](../../../README.md)

[^push]: [git push reference](https://git-scm.com/docs/git-push)
[^fetch]: [git fetch reference](https://git-scm.com/docs/git-fetch)
[^log]: [git log reference](https://git-scm.com/docs/git-log)
