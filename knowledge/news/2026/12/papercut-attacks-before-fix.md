---
type: News Brief
title: Attackers target PaperCut print servers; the fix arrives on 28 December
description: PaperCut reports attacks on NG and MF servers that can be reached from the internet, and asks customers to block that access until the fix is released.
tags: [news, security, vulnerability]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-03-25
sources:
  - id: papercut-notice
    resource: https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/
    title: "Advance notice: PaperCut NG/MF security update"
---

# Attackers target PaperCut print servers; the fix arrives on 28 December

## What happened

PaperCut makes software that many organizations use to manage printing. In a
notice updated on 24 December 2026, it said that attackers are targeting
PaperCut NG and MF servers that can be reached from the internet. It describes
the attacks as complex, multi-step, and generated with AI.[^papercut-notice]

The fix is not out yet. Versions 26.0.8 and 25.0.15 are planned for **28 December
at 23:00 UTC**. The notice also shows this as 29 December, in its own time zone.[^papercut-notice]

## Why it matters

Until the release, blocking access is the main protection. Installing the 10
December update is not enough. PaperCut says the timing is probably deliberate,
because fewer people are at work during the holidays.[^papercut-notice]

PaperCut has not published the flaw numbers or technical details. It will do so
with the release. It also warns that attackers can turn a published fix into an
attack within 24 to 48 hours, so a slow update is a
risk.[^papercut-notice]

## What to do

1. **Now:** find out whether your PaperCut server can be reached from the
   internet, also through a reverse proxy. If it can, block that access.
2. **Now:** look for administrator accounts you do not know, unexpected
   configuration changes, plugin files you did not add in `server/lib-ext/`, and
   a missing or shortened `server.log`. PaperCut lists more
   signs.[^papercut-notice]
3. **28 or 29 December:** plan a maintenance window and install the new version
   soon after its release. Check the notice first, because the time can change.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^papercut-notice]: [Advance notice: PaperCut NG/MF security update](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)
