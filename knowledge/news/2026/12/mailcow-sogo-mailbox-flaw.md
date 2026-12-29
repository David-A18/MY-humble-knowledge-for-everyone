---
type: News Brief
title: Mailcow flaw can open every mailbox without a login; attacks are reported
description: A flaw in the SOGo webmail part of mailcow affects default installations, and version 2026-12b fixes it.
tags: [news, security, vulnerability, email, docker]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-29
stale_after: 2027-03-29
sources:
  - id: release
    resource: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b
    title: "mailcow 2026-12b release notes"
---

# Mailcow flaw can open every mailbox without a login; attacks are reported

## What happened

Mailcow is a free set of Docker containers for running your own email server. On 28
December 2026, the project released version 2026-12b with a critical security
fix.[^release]

The flaw is in SOGo, the part that provides webmail and calendars. Anyone can read
files in the SOGo container without a login, and then use them to get access to every
mailbox. The project says it has reports that attackers already use the
flaw.[^release]

## Why it matters

SOGo is on by default, so most mailcow servers are affected.[^release] A mailbox is
also a key to other accounts, because password reset links arrive there.

The fix was visible in SOGo's public source code for more than three weeks, but SOGo
had not made a release with it. Mailcow added the fix
itself.[^release] If you run SOGo without mailcow, check with your supplier whether
your version has the fix.

## What to do

1. Update mailcow to 2026-12b.
2. If you set `DOVECOT_MASTER_PASS` in `mailcow.conf`, change it **after** the
   update.[^release]
3. If you cannot update now, set `SKIP_SOGO=y` in `mailcow.conf` and run
   `docker compose up -d`, then `docker compose restart`. This turns off webmail,
   calendar and contact sync, and ActiveSync. The release notes also give filter
   rules for Nginx if you need to keep SOGo on.[^release]
4. Look in your logs for access that you do not recognize. An update does not undo
   earlier access.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^release]: [mailcow 2026-12b release notes](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)
