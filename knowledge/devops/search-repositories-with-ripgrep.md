---
type: How-to Guide
title: Search a repository with ripgrep
description: Find literal text in selected files and diagnose matches hidden by ignore rules.
tags: [devops, ripgrep, search]
status: draft
audience: Developers and documentation contributors
maintainer: unassigned
sources:
  - id: ripgrep-guide
    title: Official ripgrep user guide
    resource: https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md
  - id: ripgrep-install
    title: Official ripgrep installation instructions
    resource: https://github.com/BurntSushi/ripgrep#installation
---

# Search a repository with ripgrep

Install ripgrep for your platform and confirm that `rg --version` runs.
Use the following commands from the knowledge-base checkout to locate a
term and see which Markdown files were eligible for the search.
[^ripgrep-install][^ripgrep-guide]

## Search Markdown for literal text

```bash
rg -n -F -g '*.md' -- 'ProgressDeadlineExceeded' knowledge/kubernetes
rg --files -g '*.md' knowledge/kubernetes
```

What it does: the first command displays matching lines with their
line numbers. `-F` treats the search term as literal text. The second
lists the Markdown paths selected by the same scope and glob. Quote
the glob so the shell passes it to ripgrep.[^ripgrep-guide]

## Diagnose a missing match

Start with unfiltered traversal in the narrowest directory that contains
the file. ripgrep normally skips ignored and hidden paths. Command-line
globs can override ignore rules, so leave them out while diagnosing
which paths the default traversal includes.
[^ripgrep-guide]

```bash
rg --files knowledge/devops
rg --files --hidden --no-ignore knowledge/devops
```

What it does: compares default traversal with a listing that includes hidden
paths and disables ignore rules. If the file appears only in
this list, retry with one flag at a time to identify which filter hid
it. If the path was already listed in the default search, check the
spelling and capitalization of the literal search term.[^ripgrep-guide]

## Related links

- [DevOps index](index.md)
- [Knowledge home](../index.md)

[^ripgrep-guide]: [Official ripgrep user guide](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md)
[^ripgrep-install]: [Official ripgrep installation instructions](https://github.com/BurntSushi/ripgrep#installation)
