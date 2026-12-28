---
type: "How-to Guide"
title: "Ponytail: make a coding agent write less code"
description: "Ponytail tells a coding agent to reuse what exists and write only what is needed. How to install it, and what two independent tests found compared with its author's claims."
tags: [ai, community-projects, coding-agents, tokens, agent-skills]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/DietrichGebert/ponytail
    title: "DietrichGebert/ponytail repository and README"
  - id: jetbrains
    resource: https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/
    title: "Ponytail tested with Claude, JetBrains, July 2026"
  - id: upstash
    resource: https://upstash.com/blog/ponytail-claude-code-benchmark
    title: "Ponytail benchmark, Upstash, 14 December 2026"
  - id: issue
    resource: https://github.com/DietrichGebert/ponytail/issues/126
    title: "Issue 126 on the first benchmark"
  - id: hn
    resource: https://news.ycombinator.com/item?id=48527946
    title: "Hacker News discussion of Ponytail"
---

# Ponytail: make a coding agent write less code

Ponytail is a plugin that pushes a coding agent towards the smallest solution that works. Two independent tests confirm that it reduces code and cost, with no clear loss of quality, but usually by less than its author reports. It helps most on larger, open-ended work.

## Who made it

| | |
| --- | --- |
| Project | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) |
| Made by | Dietrich Gebert and contributors |
| Licence | MIT |

## The idea

Before writing code, the agent goes down this list and stops at the first answer that works:[^repo]

1. Does this need to exist at all?
2. Is it already in this project?
3. Does the language's standard library do it?
4. Does the platform do it, for example the browser?
5. Does a package we already have do it?
6. Can it be one line?
7. If not, write the least that works.

It must not save lines on input checks, error handling, security or accessibility.

## How to use it

In Claude Code:

```text
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

What it does: adds the project as a plugin source and installs it, including the part that switches it on in each session.

| Command | Use it to |
| --- | --- |
| `/ponytail lite`, `full` or `ultra` | Choose how strict it is |
| `/ponytail off` | Turn it off |
| `/ponytail-review` | Find code to remove in your current changes |
| `/ponytail-audit` | Look for excess in the whole project |

Install the plugin, not a copy of the skill file. In the JetBrains test, the bare skill never started by itself in ten attempts.[^jetbrains] The project also has a Codex version, and an `AGENTS.md` file for other agents.

## What the tests say

| Test | Code | Cost | Time |
| --- | ---: | ---: | ---: |
| The author, 39 tasks[^repo] | 53% less | 26% less | 41% less |
| Upstash, on the author's tasks[^upstash] | 56% less | 31% less | 42% less |
| Upstash, on nine tasks of its own[^upstash] | 34% less | 15% less | 22% less |
| JetBrains, 80 paired tasks[^jetbrains] | 15% less | 10% less | 11% less |

Read the table with care:

- The tests used different versions, models and tasks, so the rows cannot be compared exactly.
- The JetBrains fall in code could be chance. Its fall in cost was statistically solid. On large builds the fall in code was about 31%.
- Neither test saw a clear loss of quality. In the Upstash runs that had an automatic check, 133 of 135 passed with Ponytail and 134 of 135 without.
- Upstash saw no cost saving on small, precise tasks. It also saw a date picker shrink from 343 lines to 10. The agent with Ponytail said it had not run the type check on that file, while the agent without it had checked its work.

## What people say

- **Colin Eberhardt** criticised the first benchmark in a detailed issue, and the author rebuilt it.[^issue] That is how open review should work.
- **user2722** on Hacker News found the Java it wrote too compact to read easily.[^hn]

## When to use something else

Skip it for small, exact edits, for teaching code where extra steps help the reader, and in teams with a more explicit style. Always run your type check and tests on the shorter version, because the agent may not.

## Evidence and limits

This page was written from the repository and the two published tests, read on 25 December 2026. We did not repeat the tests. Results depend on your model and your code.

## Related links

- [Agent Skills by Addy Osmani](agent-skills.md)
- [Claude Code mods](claude-code-mods.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [DietrichGebert/ponytail repository and README](https://github.com/DietrichGebert/ponytail)
[^jetbrains]: [Ponytail tested with Claude, JetBrains, July 2026](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/)
[^upstash]: [Ponytail benchmark, Upstash, 14 December 2026](https://upstash.com/blog/ponytail-claude-code-benchmark)
[^issue]: [Issue 126 on the first benchmark](https://github.com/DietrichGebert/ponytail/issues/126)
[^hn]: [Hacker News discussion of Ponytail](https://news.ycombinator.com/item?id=48527946)
