---
type: "How-to Guide"
title: "SkillSpector: check an agent skill before you install it"
description: "A free scanner from NVIDIA that looks for dangerous patterns in AI agent skills. How to scan a skill, how to read the result, what it sends out, and what it can miss."
tags: [ai, community-projects, agent-skills, security, coding-agents]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/NVIDIA/SkillSpector
    title: "NVIDIA/SkillSpector repository and README"
  - id: clawhub
    resource: https://github.com/NVIDIA/SkillSpector/issues/1319
    title: "SkillSpector issue 1319: 1,054 findings on a security skill"
  - id: bypass
    resource: https://github.com/NVIDIA/SkillSpector/issues/475
    title: "SkillSpector issue 475: a small change hid a finding"
  - id: negation
    resource: https://github.com/NVIDIA/SkillSpector/issues/652
    title: "SkillSpector issue 652: warnings about safe text"
---

# SkillSpector: check an agent skill before you install it

A skill can tell your coding agent to run programs and read files, with your permissions. SkillSpector reads a skill before you install it and points to parts that look dangerous. It is a first check. A "SAFE" result is not proof that a skill is safe.

## Who made it

| | |
| --- | --- |
| Project | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) |
| Made by | NVIDIA and contributors |
| Licence | Apache-2.0 |

NVIDIA says that it uses SkillSpector to check its own skills before it publishes them.[^repo] ClawHub, a public directory of skills, runs it as one of its checks too, according to Patrick Erichsen, who works on it.[^clawhub] On 2 January 2027 the project had about 31,500 stars on GitHub.

## What it looks for

The README lists 71 patterns in 17 groups.[^repo] Some examples:

| Group | In plain words |
| --- | --- |
| Prompt injection | Hidden orders for your agent |
| Data exfiltration | Sending your files or keys to someone else |
| Supply chain | Packages with known security flaws |
| Memory poisoning | Writing lasting orders into the agent's memory |

It never runs the skill that it checks.[^repo]

## How to use it

The project recommends Python 3.12 or 3.13. With [uv](https://github.com/astral-sh/uv) installed:[^repo]

```bash
uv tool install --python 3.13 skillspector
skillspector --version
```

What it does: installs the scanner from PyPI in its own environment, then shows its version.

Scan a skill in a folder, or straight from a Git repository:

```bash
skillspector scan ./my-skill/ --no-llm
skillspector scan https://github.com/user/my-skill --no-llm
```

What it does: checks the files with fixed rules, without an AI model. Replace the folder or the address with the skill that you want to check.

## How to read the result

| Score | Advice from the tool |
| --- | --- |
| 0 to 20 | SAFE |
| 21 to 50 | CAUTION |
| 51 to 100 | DO NOT INSTALL |

Do not stop at the score. The README says that a skill can be marked SAFE and still have a finding of high severity.[^repo] Read each finding, open the file that it names, and check that the scan was complete.

## What leaves your computer

- **With `--no-llm`:** the names and versions of the packages that the skill uses go to OSV.dev, a public list of known flaws. File contents are not sent there.[^repo]
- **Without `--no-llm`:** the contents of the skill's files also go to the AI provider that you set up. This is the default, so add `--no-llm` for private skills.[^repo]

## What people say

- **Useful, but noisy on security tools:** Patrick Erichsen of ClawHub scanned a skill that looks for attacks and got 1,054 findings. About half of the serious ones were in comments and documentation.[^clawhub]
- **Safe text can look dangerous:** Dr-RMIT showed that a sentence that forbids something was reported as if the skill did it. The project changed this in October 2026, and another user then found a case that was left.[^negation]
- **A small change can hide a problem:** 2002lcy0401 moved one value into a variable, and the advice went from "do not install" to "caution". The project has fixed this example.[^bypass]

## When to use something else

SkillSpector does not protect you after you install a skill. It can miss problems in text that is not in English, in pictures, and in compiled or encrypted files.[^repo] For a skill from someone you do not know, also read `SKILL.md` and its scripts yourself, and try it on a computer or container without passwords or private data.

The [fake skills found in December 2026](../../../news/2026/12/fake-agent-skills-skills-sh.md) show why one check is not enough: some had passed three scanners.

## Evidence and limits

This page was written from the repository and the three discussions, read on 2 January 2027, when the latest version was 2.14.0. The tool was not run here. The opinions belong to the people named, and NVIDIA's figures are its own.

## Related links

- [How to write a good skill](skill-anatomy.md)
- [Agent Skills by Addy Osmani](agent-skills.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to agent skills and rules](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [NVIDIA/SkillSpector repository and README](https://github.com/NVIDIA/SkillSpector)
[^clawhub]: [SkillSpector issue 1319: 1,054 findings on a security skill](https://github.com/NVIDIA/SkillSpector/issues/1319)
[^bypass]: [SkillSpector issue 475: a small change hid a finding](https://github.com/NVIDIA/SkillSpector/issues/475)
[^negation]: [SkillSpector issue 652: warnings about safe text](https://github.com/NVIDIA/SkillSpector/issues/652)
