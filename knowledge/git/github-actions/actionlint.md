---
type: How-to Guide
title: Validate GitHub Actions workflows with actionlint
description: Check workflow syntax locally and understand which failures still need a hosted run.
tags: [git, github-actions, ci, actionlint]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: usage
    resource: https://github.com/rhysd/actionlint/blob/v1.7.12/docs/usage.md
    title: actionlint v1.7.12 usage
  - id: checks
    resource: https://github.com/rhysd/actionlint/blob/v1.7.12/docs/checks.md
    title: actionlint v1.7.12 checks
  - id: release
    resource: https://github.com/rhysd/actionlint/releases/tag/v1.7.12
    title: actionlint v1.7.12 release
  - id: syntax
    resource: https://docs.github.com/actions/writing-workflows/workflow-syntax-for-github-actions
    title: GitHub Actions workflow syntax
---

# Validate GitHub Actions workflows with actionlint

Use actionlint before pushing a workflow change. It checks rules specific to
GitHub Actions, including job keys, expression types, and job dependencies.
Install the binary for your platform from the upstream release. The example
below was checked with version 1.7.12.[^checks][^release]

## Check a workflow file

Save this as `workflow.yml` outside `.github/workflows` so the example runs
only when you ask actionlint to check it.[^usage][^syntax]

```yaml
name: Example
on: workflow_dispatch
jobs:
  test:
    run-on: ubuntu-latest
    steps:
      - run: echo Ready
```

The fixture has a spelling error in the runner key. From the directory
containing the file, run the workflow checks with optional script linters
disabled so the result is reproducible without those tools.[^usage]

```bash
actionlint -shellcheck= -pyflakes= workflow.yml
```

Expect an unexpected-key diagnostic for `run-on` and a missing-`runs-on`
diagnostic. Change `run-on` to `runs-on` and repeat the command. In the local
rehearsal, the invalid file exited with status 1 and the corrected file
exited with status 0.[^syntax]

## Use it during review

- Run `actionlint` from the repository root to check the workflow directory.
  Close to the change, passing a path checks a single file.[^usage]
- Install ShellCheck and omit `-shellcheck=` to check eligible Bash or
  POSIX shell steps as well. Run ShellCheck on external shell scripts
  directly.[^checks]
- Review pinned action references against the upstream repository, then
  run the workflow on GitHub to verify action resolution, runner setup, and
  the behavior of each step.[^checks][^syntax]

## Related links

- [GitHub Actions](index.md)
- [Workflow structure](workflow-structure.md)
- [ShellCheck quoting and CI](../../devops/code-quality/shellcheck.md)
- [Knowledge home](../../index.md)

[^usage]: [actionlint v1.7.12 usage](https://github.com/rhysd/actionlint/blob/v1.7.12/docs/usage.md)
[^checks]: [actionlint v1.7.12 checks](https://github.com/rhysd/actionlint/blob/v1.7.12/docs/checks.md)
[^release]: [actionlint v1.7.12 release](https://github.com/rhysd/actionlint/releases/tag/v1.7.12)
[^syntax]: [GitHub Actions workflow syntax](https://docs.github.com/actions/writing-workflows/workflow-syntax-for-github-actions)
