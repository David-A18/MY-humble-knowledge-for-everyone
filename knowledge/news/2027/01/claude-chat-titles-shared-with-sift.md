---
type: News Brief
title: Anthropic sent Claude chat titles to an outside company by mistake
description: Titles of chats, projects, and artifacts went to the fraud-detection company Sift from June 2024 to December 2026, and some titles can contain words from prompts.
tags: [news, ai, privacy]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2027-01-02
stale_after: 2027-04-02
sources:
  - id: sift-notice
    resource: https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider
    title: "Claude Help Center: Chat titles and location data erroneously shared with our fraud prevention provider"
  - id: test-notice
    resource: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
    title: "Claude Help Center: Removing a fraud prevention test from Claude"
---

# Anthropic sent Claude chat titles to an outside company by mistake

## What happened

Anthropic, the company that makes Claude, says that it sent the titles of chats, projects,
and artifacts to Sift by mistake. Sift is a company that helps it find fake accounts and
fraud. Anthropic says that it should not have sent this data, that it is fixing the
problem, and that Sift is working with it to delete the data.[^sift-notice]

## Why it matters

Claude usually writes a short title for each chat, but a title can also repeat the exact
words of a prompt. Private or work information can be in a title.[^sift-notice]

| Where you used Claude | When titles were sent |
| --- | --- |
| Claude on the web and Claude Desktop, all plans | June 2024 to December 2026 |
| Claude Code on the web | January to May 2026 |
| Claude Code in Claude Desktop | January to December 2026 |
| Claude Duet on the web and in Claude Desktop | September to December 2026 |

This table, and the details below, come from Anthropic's notice:[^sift-notice]

- **Also shared in some cases:** page addresses that contained a prompt or search words,
  and the location of phones where the user had given the Claude app access to location.
- **Not shared:** full conversations, and API requests and responses. Titles were not sent
  from the API, Amazon Bedrock, Google Vertex AI, Microsoft Foundry, or Claude Code in the
  terminal.

Sift has told Anthropic that it does not use the titles to train its models. The notice
does not say how many people are affected. Anthropic is still investigating.[^sift-notice]

In a separate notice, Anthropic said that it had removed a fraud test from Claude Desktop.
The test ran from 15 to 27 December and collected device details, such as hardware and
network settings. It reached fewer than 10 percent of Free, Pro, Max, and Ultra accounts
that used the app.[^test-notice]

## What to do

1. Refresh open Claude tabs and restart Claude Desktop. On a phone, check that the app is
   version 1.260709 or later.[^sift-notice]
2. Look through your chat and project titles. If one contains a password or a key, change
   that password or key.
3. If you use Claude at work with private data, tell the person who is responsible for
   privacy. They can decide whether your organization has to do more.
4. Check whether the Claude app on your phone needs your location. If not, turn that
   access off.

This is a useful lesson for every AI tool: titles, file names, and web addresses can hold
private information too. Do not put secrets in them.

## Related links

- [January 2027](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^sift-notice]: [Claude Help Center: Chat titles and location data erroneously shared with our fraud prevention provider](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)
[^test-notice]: [Claude Help Center: Removing a fraud prevention test from Claude](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude)
