---
type: "How-to Guide"
title: "claude-mem: memory between coding sessions"
description: "claude-mem records what happened in each Claude Code session and brings back the useful parts in the next one. How to install it, privacy settings to change, and limits."
tags: [ai, community-projects, claude-code, memory, privacy]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/thedotmack/claude-mem
    title: "thedotmack/claude-mem repository and README"
  - id: issue
    resource: https://github.com/thedotmack/claude-mem/issues/4138
    title: "Issue 4138 on the token saving figure"
  - id: hn
    resource: https://news.ycombinator.com/item?id=50779783
    title: "Hacker News comment from a claude-mem user"
---

# claude-mem: memory between coding sessions

claude-mem gives a coding agent a memory. While you work, it writes short notes about what was done and decided, and the next session starts with an index of them. It is easy to install, but it sends usage statistics by default, so check the settings below first.

## Who made it

| | |
| --- | --- |
| Project | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) |
| Made by | The GitHub user thedotmack and contributors |
| Licence | Apache-2.0 |

## How it works

1. Small hooks notice what happens in a session.
2. A second agent, running in the background, turns that into short notes.
3. The notes are stored in a database on your computer, in `~/.claude-mem`.
4. A new session gets a short index, not the whole history.[^repo]

When the agent needs more, it searches in three steps: find a list of matches, look at what happened around one, then open only the notes it needs. The same idea helps in any search: show little first, and detail on request.

## How to use it

You need Node.js 20.19 or later in the 20 series, or 22.12 or later.

```bash
npx claude-mem install
```

What it does: installs the hooks and the background program. The README warns that `npm install -g claude-mem` does not set these up.

Then work as usual. In a later session, ask something like "what did we decide about the login page last week?"

## Settings to check first

| Setting | By default | To change it |
| --- | --- | --- |
| Usage statistics | On | `npx claude-mem telemetry disable` |
| Automatic updates | On | Set `CLAUDE_MEM_AUTO_UPDATE=false` |
| Private text | Recorded, unless marked | Put it between `<private>` and `</private>` |
| Screenshots | Kept | Review the image settings in the README |
| Cloud copy | Off | It is a paid extra. Leave it off to keep notes local |

These were the defaults in version 17.20.5.[^repo] A memory file can hold secrets, customer data or private decisions, so protect the folder as you protect your code.

## What people say

- **mr_roboto** on Hacker News was not impressed: with many notes, there was too much noise.[^hn]
- **On saving tokens**, the README is careful. It says its ratio for the three-step search is not a measured saving for a whole session.[^repo][^issue] The background agent also uses tokens.

## When to use something else

Try a simple file first. A short handover note at the end of a session, or a project instructions file, is easy to read, share and correct. Use claude-mem when you have many sessions and cannot remember where a decision was made.

## Evidence and limits

This page was written from the repository, its README and the linked comments, read on 25 December 2026. Nothing was installed here. No independent measurement of better results was found.

## Related links

- [Graphify](graphify.md)
- [QMD and hybrid search](qmd-hybrid-search.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to memory and search](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [thedotmack/claude-mem repository and README](https://github.com/thedotmack/claude-mem)
[^issue]: [Issue 4138 on the token saving figure](https://github.com/thedotmack/claude-mem/issues/4138)
[^hn]: [Hacker News comment from a claude-mem user](https://news.ycombinator.com/item?id=50779783)
