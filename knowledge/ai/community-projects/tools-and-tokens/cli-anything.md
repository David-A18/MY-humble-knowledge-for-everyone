---
type: "How-to Guide"
title: "CLI-Anything: let an agent drive desktop software"
description: "CLI-Anything, from the HKUDS group, wraps programs such as Blender, GIMP and LibreOffice in commands an AI agent can run. What it does, how to start, and its limits."
tags: [ai, community-projects, cli, coding-agents, automation]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/HKUDS/CLI-Anything
    title: "HKUDS/CLI-Anything repository and README"
  - id: paper
    resource: https://arxiv.org/abs/2606.03854
    title: "CLI-Anything technical report"
  - id: pr
    resource: https://github.com/HKUDS/CLI-Anything/pull/212
    title: "Browser automation benchmark, pull request 212"
  - id: hn
    resource: https://news.ycombinator.com/item?id=47734871
    title: "Hacker News comment on the browser benchmark"
---

# CLI-Anything: let an agent drive desktop software

CLI-Anything gives programs made for a mouse a set of text commands, so an AI agent can use them. You can install a ready-made wrapper from its catalogue, or ask your coding agent to build one from a program's source code.

## Who made it

| | |
| --- | --- |
| Project | [HKUDS/CLI-Anything](https://github.com/HKUDS/CLI-Anything) |
| Made by | The HKUDS group and its contributors on GitHub |
| Licence | Apache-2.0 |
| Paper | [Technical report on arXiv](https://arxiv.org/abs/2606.03854)[^paper] |

## Use a ready-made wrapper

You need Python 3.10 or later.[^repo]

```bash
pip install cli-anything-hub
cli-hub search image
cli-hub info gimp
cli-hub install gimp
```

What it does: installs the catalogue tool, looks for image programs, shows the details of the GIMP wrapper, and installs it.

The wrapper is not the program. If it drives GIMP, Blender or LibreOffice, install that program too.[^repo]

To let an agent look through the catalogue on its own, add the project's skill:

```bash
npx skills add HKUDS/CLI-Anything --skill cli-hub-meta-skill -g -y
```

What it does: adds one skill, for all your projects, that teaches a compatible agent to find and install the right wrapper.

## Build a new wrapper

In Claude Code, add the plugin and point it at the source code:

```text
/plugin marketplace add HKUDS/CLI-Anything
/plugin install cli-anything
/cli-anything ./gimp
```

What it does: adds the project's plugin, then runs its seven-phase process to write commands, tests and a skill file for the program in `./gimp`.

Then use `/cli-anything:refine` to fill gaps and `/cli-anything:validate` to check the result against the project's rules. On Windows, install Git for Windows or use WSL first, because the plugin needs `bash`.[^repo]

## What people say

- **The authors** report more than 2,400 passing tests across their wrappers, and show demos in FreeCAD, Blender and Draw.io.[^repo] That is the project's own count.
- **A critical test.** The author of a Safari MCP server compared the two approaches for controlling a browser, and reported that MCP won by a wide margin.[^pr][^hn] They have a stake in the result, but the lesson is fair: commands suit work you can describe in one line, and suit a live, changing screen less well.

## Before you use it

The project names three limits itself:[^repo]

- It needs a strong model. Smaller ones can write incomplete wrappers.
- It needs source code. Results drop when only a compiled program is available.
- One run is rarely enough. Expect to refine.

A wrapper runs on your computer with your permissions. Read what you install, and try it on copies of your files. The project's history includes fixes for unsafe file paths in two wrappers, which is a good sign of care and a reminder of the risk.

## Evidence and limits

This page was written from the repository, its README and the linked discussion, read on 25 December 2026. Nothing was installed or tested here. The test count and demos come from the authors.

## Related links

- [Cloudflare Code Mode](cloudflare-code-mode.md)
- [Create AI tools for Claude and Codex](../../ai-tooling/create-ai-tools-for-claude-and-codex.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to tools and tokens](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [HKUDS/CLI-Anything repository and README](https://github.com/HKUDS/CLI-Anything)
[^paper]: [CLI-Anything technical report](https://arxiv.org/abs/2606.03854)
[^pr]: [Browser automation benchmark, pull request 212](https://github.com/HKUDS/CLI-Anything/pull/212)
[^hn]: [Hacker News comment on the browser benchmark](https://news.ycombinator.com/item?id=47734871)
