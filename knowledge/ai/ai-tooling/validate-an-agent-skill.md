---
type: How-to Guide
title: Validate an Agent Skill before sharing it
description: Check the SKILL.md format and confirm that the target client activates the skill on the right tasks.
tags: [ai, ai-tooling, agent-skills]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: skill-format
    title: Agent Skills specification
    resource: https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx
---

# Validate an Agent Skill before sharing it

## Purpose

Check that a skill follows the shared format and that your target client
uses it for the tasks you intended.[^skill-format]

## Prepare a minimal skill

Start with a directory named `review-release-notes` and a file inside it
named `SKILL.md`. The frontmatter `name` must match the directory name.
Describe both the task and when the agent should use it.[^skill-format]

```markdown
---
name: review-release-notes
description: Check draft release notes for missing upgrade steps. Use when reviewing a release note or changelog entry.
---

Read the draft and the linked upgrade instructions.
List any required upgrade steps missing from the draft.
```

## Check the format

Install the upstream [reference validator](https://github.com/agentskills/agentskills/tree/main/skills-ref).
From the directory containing the skill folder, run:[^skill-format]

```bash
skills-ref validate ./review-release-notes
```

A successful result confirms the frontmatter and naming checks. If it
fails, check the exact file name, the directory-name match, and whether
both required frontmatter fields are present.[^skill-format]

## Check activation in the target client

The specification describes how clients can discover metadata before
loading the full instructions.[^skill-format] Once your client can see
the skill, try these two prompts in fresh sessions:

| Prompt | Expected behavior |
| --- | --- |
| Review this draft changelog for missing upgrade steps. | The client selects the skill and follows its review steps. |
| Explain what a Git tag is. | The client answers without selecting the release-note skill. |

Where the client shows skill activation, use that evidence. If the
format passes but the client never selects the skill, check the client's
skill discovery settings. If it selects the skill for unrelated prompts,
narrow the description and repeat both checks.

## Related links

- [AI tooling index](index.md)
- [Create AI tools for Claude and Codex](create-ai-tools-for-claude-and-codex.md)
- [AI index](../index.md)
- [Repository index](../../../README.md)

[^skill-format]: [Agent Skills specification](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/docs/specification.mdx)
