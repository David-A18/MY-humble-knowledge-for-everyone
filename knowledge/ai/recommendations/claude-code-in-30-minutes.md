---
type: "How-to Guide"
title: "Claude Code in 30 minutes: advice from its creator"
description: "Every tip from Boris Cherny's 28-minute talk on Claude Code, in simple words: ask first, plan, let it check its work, share context, automate, and work in parallel."
tags: [ai, recommendations, claude-code, coding-agents, workflow]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: talk
    resource: https://www.youtube.com/watch?v=6eBSHbLKuN0
    title: "Mastering Claude Code in 30 minutes, Boris Cherny, Anthropic, 22 May 2025"
  - id: explainx
    resource: https://explainx.ai/blog/boris-cherny-mastering-claude-code-30-minutes-talk-tips-claude-md-plan-first-2026
    title: "Every tip from the talk, Yash Thakker, explainx.ai"
  - id: balic
    resource: https://www.nibzard.com/claude-code
    title: "Claude Code guide based on the talk, Nikola Balić"
  - id: best
    resource: https://code.claude.com/docs/en/best-practices
    title: "Best practices, Claude Code documentation"
  - id: memory
    resource: https://code.claude.com/docs/en/memory
    title: "Memory and CLAUDE.md, Claude Code documentation"
---

# Claude Code in 30 minutes: advice from its creator

Boris Cherny created Claude Code at Anthropic, and gave this talk in May 2025. The main message is simple: ask questions first, agree a plan before any code, and give Claude a way to check its own work. This page explains every tip, and marks the ones that have changed since.

Watch the original: [Mastering Claude Code in 30 minutes](https://www.youtube.com/watch?v=6eBSHbLKuN0), 28 minutes, on Anthropic's channel.[^talk]

## If you only have five minutes

1. Open a project and ask Claude three questions about it. Change nothing.
2. For your next task, add: "Before you write code, make a plan and wait for my approval."
3. Tell Claude which command proves that the work is correct, such as `npm test`.
4. Write that command in a short `CLAUDE.md` file, and share it with your team.

## 1. Set up your tools once

| Do this | Why |
| --- | --- |
| Run `/terminal-setup` | You can start a new line with Shift+Enter |
| Run `/theme` | Choose light, dark or colour-blind-friendly colours |
| Run `/install-github-app` | You can mention Claude in GitHub issues and pull requests |
| Allow the safe commands you use often | Fewer questions about the same command |
| Turn on dictation | Speaking makes it easier to give a long, exact request |

His view of prompts is relaxed: talk to Claude as you would to another engineer.[^explainx]

## 2. Ask questions before you edit

This is his first recommendation for anyone new. Ask about the code before you change it:

```text
How is the PaymentClient class created, and where is it used?
Look through the git history: why does this function have so many arguments?
What did I ship this week?
```

What it does: makes Claude read the files and the history, and explain them. The wording is ours, based on his examples.

- You learn what Claude understands alone, and where it needs help.
- New engineers can find answers without waiting for a colleague. He said that learning the codebase at Anthropic went from two or three weeks to two or three days. That is the company's own figure.
- Nothing is indexed first. Claude reads the files when you ask, so you can start at once. He also said that the code is not used to train models. Check the current privacy terms for your plan.

## 3. Agree a plan before code

A large request can produce the wrong thing. Ask for ideas and a plan, and approve it first. You do not need a special mode: one sentence is enough.

| Way of working | Good for |
| --- | --- |
| Explore, plan, approve, code, commit | Larger changes |
| Write tests, commit, code until they pass, commit | Behaviour you can describe exactly |
| Code, look at a screenshot, improve | Screens and pages |

He also uses very short requests for routine work, such as asking it to commit, push and open a pull request. Claude reads the project's history to copy its style.

## 4. Give Claude your team's tools

- **Command-line tools.** Say that the tool exists, and tell Claude to read its `--help`. If you use it often, put it in `CLAUDE.md`.
- **MCP servers.** Add the server and say what it is for.

The aim is that Claude can use what your team already uses.

## 5. Let it check its own work

This is the tip with the biggest effect on quality. When Claude can see the result, it can improve it. Without that, you are the only check.

| Work | A check it can run |
| --- | --- |
| Code | Unit tests, type check, linter |
| A web page | A browser screenshot next to the design |
| A phone app | A screenshot of the simulator |

His example: from a design image, the first version of a page is good, and after two or three rounds it is often nearly right. Ask for the proof, too: the command and its output, not only "it works".[^best]

## 6. Give it the right context

Claude is missing what your team knows from experience. The simplest way to share it is a file named `CLAUDE.md`, which is read at the start of each session.

| Place | For |
| --- | --- |
| `CLAUDE.md` in the project | The team. Keep it in Git |
| `CLAUDE.local.md` | Only you, in this project. Keep it out of Git |
| `~/.claude/CLAUDE.md` | Only you, in all projects |
| `CLAUDE.md` in a subfolder | Read when Claude works in that folder |
| A file managed by the company | Everyone in the organisation |

Put in the usual commands, decisions that the code does not explain, and the style you want. Keep it short, because every line is read every time. The documentation suggests fewer than 200 lines.[^memory]

Two more ways to give context: type `@` and a file name to include a file, and save a repeated request as a command that you start with `/`.

He advises spending time on this. For each piece, ask: does everyone need it, or only me? Always, or only sometimes?

## 7. Share the setup, and block what must not happen

Settings exist at three levels: you, the project and the company. Used well, one person's work helps everybody.

- **Allow** a command everyone runs, such as the shared tests.
- **Block** a command or address that must never be used. A company rule cannot be overridden by an employee.
- **Share MCP servers** in a `.mcp.json` file in the project. Teammates are asked whether to install them.

If the choices feel like too many, start with one shared `CLAUDE.md`.

## 8. Learn a few keys

| Key | What it does now |
| --- | --- |
| Shift+Tab | Changes how much Claude may do without asking |
| Esc | Stops Claude. The work so far is kept |
| Esc twice | Goes back to an earlier point |
| `!` and a command | Runs the command yourself, and shows Claude the result |
| `@` | Adds a file or folder |
| Ctrl+O | Shows the details of each step |
| Ctrl+R | Searches your earlier requests |

A habit worth copying: if an edit is almost right, press Esc, name the one line that is wrong, and ask again.

`claude --continue` opens your last session, and `claude --resume` lets you choose one.

## 9. Use it inside scripts

`claude -p` runs one request and ends, so it can work with other programs:

```bash
git status | claude -p "Summarise what changed" --output-format json
```

What it does: sends the list of changed files to Claude and returns the answer as data for another program.

Anthropic used this in automatic checks and when investigating incidents. Allow only the tools that the job needs.

## 10. Work in parallel

He called himself a simple user, with one session at a time and a few tabs. Heavy users run several at once: separate copies of the project, git worktrees, or sessions on a remote machine that stay open.

```bash
claude --worktree feature-login
```

What it does: starts a session in its own copy of the project, so two sessions cannot overwrite each other. This option is newer than the talk.

Start with one session. Add a second when you can still review everything both produce.

## Answers to the audience

| Question | His answer |
| --- | --- |
| What was hardest to build? | Making shell commands safe without asking about each one. The answer was several levels: known read-only commands, analysis of combinations, and lists of what to allow or block |
| Can it use images? | Yes. Drag, paste or give the path of an image, such as a design |
| Why a terminal, not an editor? | People at Anthropic use many editors, and all of them have a terminal |
| Who uses it at Anthropic? | About 80% of technical staff each day, he said, researchers included |

He also thought that people might stop using code editors by the end of 2025. That did not happen in general, so read it as a hope of that moment.

## What the talk leaves out

Hooks, skills and cost get little or no time. For those, and for advice that has changed, read [What has changed since the talk](claude-code-advice-that-changed.md).

## Evidence and limits

The video's title, speaker, date and length were checked on Anthropic's channel on 25 December 2026. We could not get its full transcript. The tips come from two independent write-ups that agree with each other,[^explainx][^balic] and the current keys and commands were compared with the documentation. The examples are ours. If this page and the video differ, trust the video.

## Related links

- [What has changed since the talk](claude-code-advice-that-changed.md)
- [Agent Skills by Addy Osmani](../community-projects/agent-skills-and-rules/agent-skills.md)
- [Model Context Protocol](../ai-tooling/model-context-protocol.md)
- [Back to recommendations](index.md)
- [Back to root index](../../../README.md)

[^talk]: [Mastering Claude Code in 30 minutes, Boris Cherny, Anthropic, 22 May 2025](https://www.youtube.com/watch?v=6eBSHbLKuN0)
[^explainx]: [Every tip from the talk, Yash Thakker, explainx.ai](https://explainx.ai/blog/boris-cherny-mastering-claude-code-30-minutes-talk-tips-claude-md-plan-first-2026)
[^balic]: [Claude Code guide based on the talk, Nikola Balić](https://www.nibzard.com/claude-code)
[^best]: [Best practices, Claude Code documentation](https://code.claude.com/docs/en/best-practices)
[^memory]: [Memory and CLAUDE.md, Claude Code documentation](https://code.claude.com/docs/en/memory)
