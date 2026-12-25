---
type: "Explanation"
title: "Claude Code mods: change how Claude Code looks and works"
description: "Mods are small programs that add panels, commands and checks inside Claude Code. How to try one, how to check it first, how to turn mods off, and where to find them."
tags: [ai, community-projects, claude-code, plugins, security]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: docs
    resource: https://code.claude.com/docs/en/plugins/mods/overview
    title: "Mods overview, Claude Code documentation"
  - id: samples
    resource: https://github.com/anthropics/claude-code-playground
    title: "Claude Code playground, Anthropic"
  - id: list
    resource: https://github.com/karanb192/awesome-claude-code-mods
    title: "Awesome Claude Code Mods, community catalogue"
---

# Claude Code mods: change how Claude Code looks and works

A mod is code that runs inside Claude Code. It can add a panel, a status band or a command, or check what Claude is about to do. Mods are an official feature, but anyone can write one, and a mod runs with your permissions, so check it before you install it.

## Who made it

| | |
| --- | --- |
| The feature | Anthropic, in [Claude Code](https://code.claude.com/docs/en/plugins/mods/overview) |
| Sample mods | [anthropics/claude-code-playground](https://github.com/anthropics/claude-code-playground) |
| Community catalogue | [karanb192/awesome-claude-code-mods](https://github.com/karanb192/awesome-claude-code-mods), CC0-1.0. It is independent, not official |

## What you need

Mods are on by default from version 2.1.287 in the terminal and 2.1.286 in the desktop app.[^docs]

```bash
claude --version
```

What it does: prints the version you have.

## Try one safely

1. Download the mod's files, without installing it.
2. List what it does:

   ```bash
   claude plugin validate ./some-mod
   ```

   What it does: shows which events the mod handles and what it asks Claude Code to do, without running it.

3. Read the code, or ask someone who can.
4. Install it from a source you trust, then reload:

   ```text
   /plugin install some-mod@some-marketplace
   /reload-plugins
   ```

   What it does: installs the mod from a marketplace you have added, and loads it into this session.

Anthropic's samples are a good first look. They include a token counter, a view of what a change could affect, and a session replay.[^samples]

## What a mod can do to you

The documentation is direct: mods are not kept in a sandbox. A mod can read and change your files, including secrets, start programs, use the network, approve tool calls, and spend your usage. Claude Code's own sandbox does not contain it.[^docs]

## Turn mods off

| You want to | Do this |
| --- | --- |
| Stop one mod | Disable its plugin in `/plugin` |
| Start one session without them | `claude --safe-mode` |
| Stop them in every session | Set `"disableAllHooks": true` in `~/.claude/settings.json` |

The last two also turn off other things, such as your own hooks. They do not stop the mods built into Claude Code.

## Where to find more

The community catalogue scanned about 10,000 mods in December 2026 and shows the access each one reports.[^list] That is a useful first filter. It is not a safety review, and being listed does not mean a mod is safe.

## Mod, skill or hook?

| You want | Use |
| --- | --- |
| Claude to follow a way of working | A [skill](skill-anatomy.md) |
| One command to run at a fixed moment | A hook |
| Something new on the screen, or logic that remembers | A mod |

## Evidence and limits

This page was written from the official documentation, the sample repository and the catalogue, read on 25 December 2026. No mod was installed here. This is a new feature and is changing quickly, so check the documentation for your version. No independent review of mods in general was found.

## Related links

- [How to write a good agent skill](skill-anatomy.md)
- [Everything Claude Code](everything-claude-code.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^docs]: [Mods overview, Claude Code documentation](https://code.claude.com/docs/en/plugins/mods/overview)
[^samples]: [Claude Code playground, Anthropic](https://github.com/anthropics/claude-code-playground)
[^list]: [Awesome Claude Code Mods, community catalogue](https://github.com/karanb192/awesome-claude-code-mods)
