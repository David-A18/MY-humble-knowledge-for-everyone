---
type: "How-to Guide"
title: "How to write a good agent skill: the skill anatomy"
description: "The parts of a good agent skill, based on the anatomy guide in Addy Osmani's Agent Skills: file layout, description, steps, excuses, warning signs and proof."
tags: [ai, community-projects, agent-skills, how-to, prompting]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: anatomy
    resource: https://github.com/addyosmani/agent-skills/blob/main/docs/skill-anatomy.md
    title: "Skill anatomy, Agent Skills repository"
  - id: wiki
    resource: https://arxiv.org/abs/2608.27454
    title: "WikiSkill paper, cited by the anatomy guide"
  - id: docs
    resource: https://code.claude.com/docs/en/skills
    title: "Skills, Claude Code documentation"
---

# How to write a good agent skill: the skill anatomy

A skill is a folder with a `SKILL.md` file that teaches an agent one way of working. A good one says when to use it, gives clear steps, and asks for proof at the end. This page explains the structure recommended by the anatomy guide in Agent Skills, with an example of our own.

## Who made it

| | |
| --- | --- |
| Guide | [docs/skill-anatomy.md](https://github.com/addyosmani/agent-skills/blob/main/docs/skill-anatomy.md) in Agent Skills |
| Made by | Addy Osmani and contributors |
| Licence | MIT |

## The folder

```text
skills/
  check-links/
    SKILL.md        required
    scripts/        optional: code the agent runs
    references/     optional: detail the agent reads only when needed
```

What it does: shows the one file you must have and the two folders you may add.

## A small example

```markdown
---
name: check-links
description: Checks every link in changed Markdown files. Use when a
  documentation page is added, moved or edited.
---

# Check links

## Process
1. List the Markdown files changed on this branch.
2. Run `npm run links`.
3. Fix each broken link, then run the check again.

## Common excuses
| Excuse | Reality |
| --- | --- |
| "I only changed one word" | A renamed heading also breaks links |

## Proof
- [ ] The last run of `npm run links` shows no errors, and its output is in the reply.
```

What it does: tells the agent when to start, what to do, which shortcut to refuse, and what to show before saying it is done.

## The parts

| Part | What to write |
| --- | --- |
| `name` | The same as the folder name |
| `description` | What it does, then "Use when…". 1,024 characters at most. Do not summarise the steps |
| Overview | One or two sentences on what the skill does and why |
| When to use | The signs that it fits, and when it does not |
| Core process | Numbered steps with real commands |
| Techniques | Detail for particular cases |
| Common rationalizations | Excuses for skipping a step, each with an answer |
| Red flags | Signs that the work is going wrong |
| Verification | A checklist where each item needs evidence |

The description matters most. The agent sees it before it opens the file, and uses it to decide whether the skill applies.[^docs] The guide warns that if you summarise the steps there, the agent may follow the summary and never read the rest.[^anatomy]

## Seven rules worth keeping

1. **Steps over facts.** Say what to do, not everything there is to know.
2. **Specific over general.** "Run `npm test`" is better than "check the tests".
3. **Proof over promises.** Ask for output, not "it should work".
4. **Answer excuses in advance.** This is the most unusual idea in the guide, and it is easy to copy.
5. **Show detail late.** Keep `SKILL.md` under 500 lines, and move long material to `references/`, one level down.
6. **Make every line earn its place.** If removing a line changes nothing, remove it.
7. **Do not depend on one model.** Write so that different agents can follow it. The guide points to research on this.[^wiki]

## Test it

1. Ask for a task that should start the skill. Did it start?
2. Ask for one that should not. Did it stay quiet?
3. Do the same task without the skill. If the result is just as good, you do not need it.

These three checks are our suggestion, not part of the guide.

## Evidence and limits

This page was written from the anatomy guide and the official documentation, read on 25 December 2026. The example is ours and was not run. The structure is one project's convention: agents require only the main file with its name and description.

## Related links

- [Agent Skills by Addy Osmani](agent-skills.md)
- [Create AI tools for Claude and Codex](../../ai-tooling/create-ai-tools-for-claude-and-codex.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^anatomy]: [Skill anatomy, Agent Skills repository](https://github.com/addyosmani/agent-skills/blob/main/docs/skill-anatomy.md)
[^wiki]: [WikiSkill paper, cited by the anatomy guide](https://arxiv.org/abs/2608.27454)
[^docs]: [Skills, Claude Code documentation](https://code.claude.com/docs/en/skills)
