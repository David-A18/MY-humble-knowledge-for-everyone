---
type: "Reference"
title: "Claude Code: what has changed since the 2025 talk"
description: "Which popular Claude Code advice is out of date and what to do now: commands and keys, project files, permissions, effort, cost, long sessions and unattended work."
tags: [ai, recommendations, claude-code, coding-agents, best-practices]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: best
    resource: https://code.claude.com/docs/en/best-practices
    title: "Best practices, Claude Code documentation"
  - id: balic
    resource: https://www.nibzard.com/claude-code
    title: "Claude Code guide based on the talk, Nikola Balić"
  - id: modes
    resource: https://code.claude.com/docs/en/permission-modes
    title: "Permission modes, Claude Code documentation"
  - id: costs
    resource: https://code.claude.com/docs/en/costs
    title: "Manage costs, Claude Code documentation"
---

# Claude Code: what has changed since the 2025 talk

The habits from the [2025 talk](claude-code-in-30-minutes.md) still work: ask, plan, check, share. Many small details do not, because the models and the tool have improved. This page lists what to stop, what to do now, and what to set up before you leave Claude working alone.

## Commands and keys that changed

| In the talk, May 2025 | Now, December 2026 |
| --- | --- |
| Install with npm | The native installer is recommended. npm still works |
| `#` saves a note | Say "remember that…", or "add this to CLAUDE.md" |
| Ctrl+R shows full output | Ctrl+O does. Ctrl+R searches earlier requests |
| Shift+Tab accepts edits | It moves through several permission modes |
| Commands live in `.claude/commands/` | They are part of skills. Old files still work |
| Claude Code SDK | Now the Claude Agent SDK |

These changes were collected by Nikola Balić.[^balic]

## Advice you can stop following

The official documentation lists advice that was right once:[^best]

| Old advice | Do this now |
| --- | --- |
| Save context at all costs | Most current models have a very large window. Still use `/clear` between tasks: it is cheaper, and answers improve |
| Write rules in CAPITALS | Write them plainly. If a rule must never break, use a hook or a deny rule |
| Say "think hard" | Set `/effort`. For one hard question, `ultrathink` still works |
| Use a subagent for a better answer | It gives the same quality. Use one for parallel work, noisy output or a fresh review |
| Tell it to keep going | Give it a check to pass |
| Describe the file layout in `CLAUDE.md` | Leave it out. Claude reads the project itself |

## What to do now

### Write only what Claude cannot find

Good lines for `CLAUDE.md` are a command that is not obvious, a decision and its reason, or a trap. For each line ask: would Claude make a mistake without it? If not, remove it. Put long procedures in a skill, which is opened only when needed.

### Know what is advice and what is a rule

| Kind | Examples | Can Claude miss it? |
| --- | --- | --- |
| Advice | A request, `CLAUDE.md`, a skill | Yes |
| Rule | A hook, a deny rule, company settings, a check in your build | No, the program applies it |

Keep the second group small, because each rule sometimes blocks something good. A useful first one is to stop Claude reading secret files such as `.env`.

### For a big task, write a specification first

Ask Claude to interview you, and to save the answers in `SPEC.md`. Then start a new session with only that file. The builder gets a clean start, and you get something to compare the result with.

### Correct early

Watch the first minute. Press Esc when it goes the wrong way. After two failed corrections, use `/clear` and write a better request with what you learned. A third correction usually adds confusion.

`/rewind` goes back to an earlier point, but does not restore files changed by shell commands. Keep using Git.

### Let it work without many questions

Approving every step makes people stop reading. In auto mode, Claude continues with routine work while a second model looks for risky actions, such as deploying or sending private data out.[^modes] It is a strong filter, not a guarantee, so put anything critical in a deny rule.

### Control cost

- Start with `/usage`, which shows where your usage goes.[^costs]
- Use `/clear` between tasks that are not related. Each request sends the whole conversation again.
- Raise the effort for difficult bugs, and lower it for quick drafts.
- Use a smaller model for simple helpers, such as one that collects files.
- Turn off MCP servers that you do not use. If a command-line tool does the job, prefer it. For very large APIs, see [Cloudflare Code Mode](../community-projects/tools-and-tokens/cloudflare-code-mode.md).

## Before you leave it alone

Answer these five questions, which come from the documentation:[^best]

1. **Does it know when it is finished?** A test, a goal or a specification.
2. **Can it check itself?**
3. **What may it touch?** Limit tools, folders and branches.
4. **What stops it?** Set a limit on turns or spending.
5. **Who approves the result?** A person, before anything is merged or deployed.

For many files, try three first:

```bash
claude -p "Update docs/setup.md to the new command names. Reply OK or FAIL." \
  --allowedTools "Read,Edit" --permission-mode dontAsk --max-turns 20
```

What it does: runs one small job that can only read and edit, refuses anything else, and stops after 20 turns. The file name is an example.

## A one-week plan

| Day | Do |
| --- | --- |
| 1 | Ask questions about a project you do not know well |
| 2 | Do one task with an approved plan |
| 3 | Give Claude a check it can run, and ask for the output |
| 4 | Cut `CLAUDE.md` down to what it cannot find alone |
| 5 | Turn one repeated job into a [skill](../community-projects/agent-skills-and-rules/skill-anatomy.md) |

The plan is our suggestion.

## Evidence and limits

This page was written from the official documentation and Balić's comparison, read on 25 December 2026. Claude Code changes often, so check a command with `/help` before you depend on it. The commands here were not run for this page.

## Related links

- [Claude Code in 30 minutes](claude-code-in-30-minutes.md)
- [Everything Claude Code](../community-projects/agent-skills-and-rules/everything-claude-code.md)
- [Create AI tools for Claude and Codex](../ai-tooling/create-ai-tools-for-claude-and-codex.md)
- [Back to recommendations](index.md)
- [Back to root index](../../../README.md)

[^best]: [Best practices, Claude Code documentation](https://code.claude.com/docs/en/best-practices)
[^balic]: [Claude Code guide based on the talk, Nikola Balić](https://www.nibzard.com/claude-code)
[^modes]: [Permission modes, Claude Code documentation](https://code.claude.com/docs/en/permission-modes)
[^costs]: [Manage costs, Claude Code documentation](https://code.claude.com/docs/en/costs)
