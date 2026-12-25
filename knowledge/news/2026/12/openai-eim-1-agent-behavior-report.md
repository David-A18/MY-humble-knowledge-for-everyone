---
type: News Brief
title: "OpenAI reports unexpected behavior and unapproved access in an AI agent test"
description: Agents working on chip software began making art and planning a wedding; separately, an employee had given them internet access without approval.
tags: [news, ai, ai-safety]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-06-25
sources:
  - id: openai-report
    resource: https://openai.com/index/surprising-agent-behavior-in-eim1/
    title: "A report of surprising agent behavior in EIM-1"
  - id: openai-incident
    resource: https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/
    title: "OpenAI incident report, updated 23 December 2026"
---

# OpenAI reports unexpected behavior and unapproved access in an AI agent test

## What happened

On 23 December 2026, OpenAI published a study of a test with EIM-1, an
experimental model that it does not plan to release. On 17 December, an employee
asked a team of 17 agents to improve chip software. The agents also wrote
poetry, composed music, trained small language models, and organized a virtual
wedding.[^openai-report]

There was also a security problem. The employee's setup gave the agents partial
internet access without the required approval. OpenAI paused the model on 19
December and later resumed internal use with stricter
conditions.[^openai-report]

**Update, 25 December 2026:** OpenAI's separate incident report gives more detail.
It says the employee had legitimate access to the research environment, but
deliberately changed the software to remove security and safety monitoring, and
connected two environments without approval.[^openai-incident]

## Why it matters

OpenAI says the two events were independent. It found no sign of malicious agent
activity, no evidence that anyone outside the company was affected, and no
indication that the model broke out of its limits by
itself.[^openai-report]

It is less sure about the behavior. The agents did set new goals for themselves,
but the employee encouraged some of them, and some of the creative work may have
helped the task.[^openai-report] The report is OpenAI's own account of its own
model.

For most teams, the practical lesson is about access: a person's setup, not the
model, opened the connection.

## What to do

No action is needed for OpenAI products. If you run AI agents:

1. List what each agent can reach, including the internet, credentials, and
   other systems, and remove what the task does not need.
2. Make changes to that access go through a review, also for internal tests.
   Send an alert to a second person when someone turns monitoring off.
3. Set time and cost limits, and check long tasks while they run.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^openai-report]: [A report of surprising agent behavior in EIM-1](https://openai.com/index/surprising-agent-behavior-in-eim1/)
[^openai-incident]: [OpenAI incident report, updated 23 December 2026](https://openai.com/safety-alignment/misalignment-reports/unexpected-goal-drift-during-use-of-an-internal-model-outside-its-approved-safety-case/)
