---
type: "How-to Guide"
title: "Agent Skills by Addy Osmani: engineering habits for coding agents"
description: "A free set of skills that makes a coding agent plan, test and review its work. What is inside, how to install one skill or all, and what experienced users say."
tags: [ai, community-projects, agent-skills, coding-agents, code-review]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/addyosmani/agent-skills
    title: "addyosmani/agent-skills repository and README"
  - id: hn
    resource: https://news.ycombinator.com/item?id=48015397
    title: "Hacker News discussion of Agent Skills"
---

# Agent Skills by Addy Osmani: engineering habits for coding agents

Agent Skills is a set of written work habits for coding agents. Each skill tells the agent how to do one job, such as writing a spec, testing or reviewing, and what proof to show at the end. Start with one skill that fixes a problem you really have, not with all of them.

## Who made it

| | |
| --- | --- |
| Project | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) |
| Made by | Addy Osmani and contributors |
| Licence | MIT |

## What is inside

There are 26 skills, arranged by stage of work, and ten commands that start them:[^repo]

| Stage | Commands | What the agent must do |
| --- | --- | --- |
| Define | `/spec` | Write down what to build before building it |
| Plan | `/plan` | Split the work into small steps that can be checked |
| Build | `/build`, `/constraints` | Work in thin slices, and agree the quality bar once |
| Verify | `/test` | Prove that it works |
| Review | `/review`, `/code-simplify`, `/webperf`, `/a11y` | Check quality, speed and accessibility |
| Ship | `/ship` | Release with a way back |

## How to use it

See what is there, then add one skill:

```bash
npx skills add addyosmani/agent-skills --list
npx skills add addyosmani/agent-skills --skill code-review-and-quality
```

What it does: lists every skill, then installs only the code review skill for your agent.

To install everything in Claude Code:

```text
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

What it does: adds the project as a plugin source, then installs all skills and commands.

Try it on a small, real task. Then compare the result with the same task done without the skill.

## What people say

A [long Hacker News discussion](https://news.ycombinator.com/item?id=48015397) shows both sides:[^hn]

- **For:** koliber argued that what helps a team of people, such as clear specs and reviews, helps an agent too.
- **Adapt it:** dmix advised picking the parts you need and changing them, instead of installing everything.
- **Against:** wg0 was sharply critical, because a model can ignore any written instruction.
- **Too long:** zmmmmm found the skills long, and turlockmike preferred to describe the result wanted, not the steps.

The critics have a point that is easy to act on. A skill is advice. If something must always happen, use a check the agent cannot skip, such as a test in your build or a hook.

## When to use something else

If your project already has clear rules and tests, one short project file may be enough. If the main problem is too much code, look at [Ponytail](ponytail.md).

## Evidence and limits

This page was written from the repository and the discussion, read on 25 December 2026. No skill was run here, and no independent measurement of this set was found. The opinions belong to the people named.

## Related links

- [How to write a good skill](skill-anatomy.md)
- [Everything Claude Code](everything-claude-code.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [addyosmani/agent-skills repository and README](https://github.com/addyosmani/agent-skills)
[^hn]: [Hacker News discussion of Agent Skills](https://news.ycombinator.com/item?id=48015397)
