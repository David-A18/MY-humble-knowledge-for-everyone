---
type: "Explanation"
title: "Everything Claude Code: lessons from a hackathon winner"
description: "Affaan Mustafa's guides and toolkit for Claude Code: context, memory, evaluation, parallel work and security, explained simply, with measured costs and criticism."
tags: [ai, community-projects, claude-code, coding-agents, security]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/affaan-m/ECC
    title: "affaan-m/ECC repository and README"
  - id: short
    resource: https://github.com/affaan-m/ECC/blob/main/the-shortform-guide.md
    title: "The shorthand guide, Affaan Mustafa"
  - id: long
    resource: https://github.com/affaan-m/ECC/blob/main/the-longform-guide.md
    title: "The longform guide, Affaan Mustafa"
  - id: security
    resource: https://github.com/affaan-m/ECC/blob/main/the-security-guide.md
    title: "The security guide, Affaan Mustafa"
  - id: cost
    resource: https://github.com/affaan-m/ECC/discussions/2504
    title: "Discussion 2504 on always-loaded tokens"
  - id: hn
    resource: https://news.ycombinator.com/item?id=50116806
    title: "Hacker News comment from an ECC user"
  - id: best
    resource: https://code.claude.com/docs/en/best-practices
    title: "Best practices, Claude Code documentation"
---

# Everything Claude Code: lessons from a hackathon winner

Affaan Mustafa won an Anthropic and Forum Ventures hackathon with a project called zenith.chat, built with a partner, and then published how they work with Claude Code. The three guides are the best part, and you can use their ideas without installing anything. The toolkit is large, so install only the pieces you need.

## Who made it

| | |
| --- | --- |
| Project | [affaan-m/ECC](https://github.com/affaan-m/ECC), first called Everything Claude Code |
| Made by | Affaan Mustafa and contributors |
| Licence | MIT |
| Guides | [Short](https://github.com/affaan-m/ECC/blob/main/the-shortform-guide.md), [long](https://github.com/affaan-m/ECC/blob/main/the-longform-guide.md) and [security](https://github.com/affaan-m/ECC/blob/main/the-security-guide.md) |

## Lessons from the short guide

The short guide covers the setup:[^short]

- **Skills hold procedures.** Put repeated work in a skill, not in a long prompt.
- **Hooks do what must always happen**, such as formatting a file after each edit.
- **Subagents get few tools.** A reviewer that cannot edit is safer.
- **Rules live in small files**, one subject each.
- **Few MCP servers at once.** The author keeps many configured but fewer than ten switched on, because tool descriptions take up context.
- **Parallel work needs separate copies.** Use git worktrees so sessions do not overwrite each other.

## Lessons from the long guide

The long guide is about long sessions and cost:[^long]

- **Write a handover note** at the end of a session: what worked and how you know, what failed, and what is left.
- **Clear or compact at a natural break**, such as after planning, not in the middle of a change.
- **Use the cheapest model that is good enough.** Keep the strongest for hard design or security work.
- **Learn from sessions.** When you solve something new, save the method as a skill.
- **Pass one stage to the next**: research, plan, build, review, verify. Each stage leaves a file for the next one.
- **Limit parallel sessions.** The author suggests three or four tasks at most, and only when they are independent.

One idea is worth a small sum. If an agent succeeds 70% of the time:

| Question | Three tries |
| --- | ---: |
| How often does at least one try succeed? | about 97% |
| How often do all three succeed? | about 34% |

The first matters when you can pick the best result. The second matters when it must work every time. The guide prints 91% for the first figure, but the sum gives 97%: 1 − 0.3 × 0.3 × 0.3.

## Lessons from the security guide

- Give the agent its own account, with short-lived access to only what it needs.
- Do untrusted work in an isolated place with no network by default.
- Treat web pages, files and tool results as untrusted. Text can be hidden in them.
- Ask a person before shell commands, sending data out, or deploying.
- Keep secrets out of memory files, keep logs, and have a way to stop everything.
- Check skills, hooks and MCP settings as you would check any software you install.[^security]

## If you want the toolkit

The README describes 72 agents, 329 skills, hooks, rules and a security scanner.[^repo]

```bash
npx ecc-universal@2.2.3 setup
```

What it does: starts the guided setup for the version current when this page was written. On Windows, use `npx.cmd`.

Do not add a manual install on top of the plugin, because the same rules then load twice. Use only the sources named in the README.

## What people say

- **gaurav0107** measured about 24,000 tokens loaded in every session by a full install, and proposed a smaller core of about 7,000.[^cost]
- **makslanies** tested two parts on a few paired tasks. A test-first skill raised quality a little but used about 74,000 more tokens per task, and a security reviewer made no measurable difference.[^cost]
- **Otterly99** on Hacker News uses only one command from it, the one that helps choose when to compact.[^hn]

These all point the same way: take the ideas, and add one piece at a time.

## What has changed since

Some of the advice comes from the time of smaller context windows. The official guidance now says most current models have a window of a million tokens, so running out is rare. A focused session is still cheaper and gives better answers.[^best]

## Evidence and limits

This page was written from the repository, its three guides and the linked discussions, read on 25 December 2026. The hackathon result is the author's own account. Nothing was installed here. The table of tries was calculated for this page.

## Related links

- [Claude Code in 30 minutes](../../recommendations/claude-code-in-30-minutes.md)
- [Agent Skills by Addy Osmani](agent-skills.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [affaan-m/ECC repository and README](https://github.com/affaan-m/ECC)
[^short]: [The shorthand guide, Affaan Mustafa](https://github.com/affaan-m/ECC/blob/main/the-shortform-guide.md)
[^long]: [The longform guide, Affaan Mustafa](https://github.com/affaan-m/ECC/blob/main/the-longform-guide.md)
[^security]: [The security guide, Affaan Mustafa](https://github.com/affaan-m/ECC/blob/main/the-security-guide.md)
[^cost]: [Discussion 2504 on always-loaded tokens](https://github.com/affaan-m/ECC/discussions/2504)
[^hn]: [Hacker News comment from an ECC user](https://news.ycombinator.com/item?id=50116806)
[^best]: [Best practices, Claude Code documentation](https://code.claude.com/docs/en/best-practices)
