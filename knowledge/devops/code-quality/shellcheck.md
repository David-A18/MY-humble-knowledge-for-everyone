---
type: How-to Guide
title: Catch shell-script quoting errors with ShellCheck
description: Diagnose a quoting issue locally and use the same checked command in CI.
tags: [devops, shellcheck, shell, code-quality]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: shellcheck-manual
    resource: https://github.com/koalaman/shellcheck/blob/v0.11.0/shellcheck.1.md
    title: ShellCheck v0.11.0 command reference
  - id: quoting
    resource: https://github.com/koalaman/shellcheck/wiki/SC2086
    title: ShellCheck diagnostic SC2086
  - id: release
    resource: https://github.com/koalaman/shellcheck/releases/tag/v0.11.0
    title: ShellCheck v0.11.0 release
---

# Catch shell-script quoting errors with ShellCheck

Run ShellCheck on a script before adding it to CI. It inspects shell code
for syntax problems and questionable behavior, including an unquoted
variable that can split a path containing spaces.[^shellcheck-manual][^quoting]

## Reproduce a warning

Install ShellCheck using the upstream release for your operating system
and architecture. The commands below use version 0.11.0. Run
`shellcheck --version` to identify the binary you are using.[^release][^shellcheck-manual]

Save this example as `report.sh`:

```sh
#!/bin/sh
file='quarterly report.txt'
printf '%s\n' $file
```

Run the linter on that file:

```bash
shellcheck -f gcc report.sh
```

What it does: prints diagnostics in a format that includes the file, line,
column, and diagnostic code. This example reports `SC2086`, which identifies
an unquoted expansion. ShellCheck can use the shebang to determine the
shell dialect.[^shellcheck-manual][^quoting]

## Fix and verify

Change the last line to:

```sh
printf '%s\n' "$file"
```

Double quotes keep the expanded filename together and prevent filename
pattern expansion. In this example, the corrected script prints
`quarterly report.txt` on one line. Run ShellCheck again, then run this
synthetic script to confirm the intended output.[^quoting][^shellcheck-manual]

```bash
shellcheck -f gcc report.sh
sh report.sh
```

## Use the check in CI

Run the same version against the intended script paths in a CI step.
ShellCheck exits with status 0 if all files pass and 1 when it finds
issues. Read the diagnostic before considering a suppression. For an
intentional exception, the manual documents a scoped `disable` directive.
Keep behavior tests alongside lint so that the workflow also checks what
the script does with representative inputs.[^shellcheck-manual]

## Evidence and limits

On 29 November 2026, the checksum-verified ShellCheck 0.11.0 Linux x86-64
binary ran under Ubuntu 26.04 in WSL. The unquoted fixture reported
`SC2086` and exited 1. The quoted fixture passed lint, and `sh` returned the
expected single line. The commands were exercised locally.

## Related links

- [Code quality](index.md)
- [DevOps](../index.md)
- [Knowledge home](../../index.md)

[^shellcheck-manual]: [ShellCheck v0.11.0 command reference](https://github.com/koalaman/shellcheck/blob/v0.11.0/shellcheck.1.md)
[^quoting]: [ShellCheck diagnostic SC2086](https://github.com/koalaman/shellcheck/wiki/SC2086)
[^release]: [ShellCheck v0.11.0 release](https://github.com/koalaman/shellcheck/releases/tag/v0.11.0)
