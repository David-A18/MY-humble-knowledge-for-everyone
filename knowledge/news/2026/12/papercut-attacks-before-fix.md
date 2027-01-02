---
type: News Brief
title: PaperCut releases the fix for print servers under attack
description: PaperCut NG and MF 26.0.8 and 25.0.15 fix seven flaws, and attackers have combined several flaws to run code on servers that can be reached from the internet.
tags: [news, security, vulnerability]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-03-25
sources:
  - id: papercut-bulletin
    resource: https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/
    title: "PaperCut NG/MF security bulletin, 29 December 2026"
  - id: papercut-notice
    resource: https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/
    title: "Advance notice: PaperCut NG/MF security update"
---

# PaperCut releases the fix for print servers under attack

## What happened

PaperCut makes software that many organizations use to manage printing. On 24 December
2026, it warned that attackers were targeting PaperCut NG and MF servers that can be
reached from the internet, before a fix was ready.[^papercut-notice]

**Update, 29 December:** the fix is out. Versions **26.0.8** and **25.0.15** fix seven
flaws, and two of them are rated critical. PaperCut knows of a small number of attacks.
They combined up to four flaws to run code on the server.[^papercut-bulletin]

## Why it matters

All versions of PaperCut NG and MF on Windows, Linux, and macOS are affected. Installing
the 10 December update is not enough.[^papercut-bulletin]

Attackers can study a published fix to find the flaw. PaperCut has warned that this can
take only 24 to 48 hours.[^papercut-notice] Servers inside a private network have a lower
risk, but PaperCut asks those customers to update too.[^papercut-bulletin]

## What to do

| Your version | What to install |
| --- | --- |
| 26.x up to 26.0.7 | 26.0.8 |
| 25.x up to 25.0.14 | 25.0.15 or 26.0.8. On Linux or macOS, choose 26.0.8, because 25.0.15 does not include some earlier fixes. |
| 24.x or older | 26.0.8. There is no fix for these versions. |

These steps and versions come from the PaperCut bulletin.[^papercut-bulletin]

1. Keep internet access to the server blocked until the update is installed and checked.
2. **Before you update**, make sure that you have a backup and read the upgrade checklist.
   Separate Release Stations stop connecting if you have not done the steps from the 10
   December bulletin.
3. Update the main server and all site servers together.
4. Look for signs of an attack, even after the update: accounts you do not know,
   unexpected scan actions, new plugin files in `server/lib-ext/`, or a missing or shortened
   `server.log`. The bulletin lists more signs.
5. If you find signs of an attack, start your incident process before you change the server.
   An update does not remove an attacker who is already inside.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^papercut-bulletin]: [PaperCut NG/MF security bulletin, 29 December 2026](https://www.papercut.com/kb/Main/papercut-ng-mf-security-bulletin-29-dec-2026/)
[^papercut-notice]: [Advance notice: PaperCut NG/MF security update](https://www.papercut.com/kb/Main/advance-notice-papercut-ng-mf-security-update-scheduled-for-tuesday-29-december-2026/)
