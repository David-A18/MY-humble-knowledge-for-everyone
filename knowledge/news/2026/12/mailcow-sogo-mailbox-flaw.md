---
type: News Brief
title: Flaw in SOGo webmail can open mailboxes without a login; mailcow is affected too
description: Attackers use a flaw in SOGo, the webmail part of mailcow; SOGo 5.12.15 and mailcow 2026-12c contain the fixes.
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
  - id: release-c
    resource: https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12c
    title: "mailcow 2026-12c release notes"
  - id: sogo-advisory
    resource: https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v
    title: "SOGo security advisory GHSA-q32f-prv7-wr9v"
  - id: sogo-release
    resource: https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15
    title: "SOGo 5.12.15 release notes"
---

# Flaw in SOGo webmail can open mailboxes without a login; mailcow is affected too

## What happened

Mailcow is a free set of Docker containers for running your own email server. On 28
December 2026, the project released version 2026-12b with a critical security
fix.[^release]

The flaw is in SOGo, the part that provides webmail and calendars. Anyone can read
files in the SOGo container without a login, and then use them to get access to every
mailbox. The project says it has reports that attackers already use the
flaw.[^release]

**Update, 31 December:** SOGo has now released its own fix, version 5.12.15, for everyone
who runs SOGo. The flaw is CVE-2026-160795, and SOGo 5.12.14 and earlier have
it.[^sogo-advisory][^sogo-release] The release also fixes other security flaws. Mailcow
2026-12c includes it.[^release-c]

## Why it matters

SOGo is on by default, so most mailcow servers are affected.[^release] A mailbox is
also a key to other accounts, because password reset links arrive there.

SOGo without mailcow is affected when the web server passes a backslash in the address to
SOGo. The Apache settings that come with SOGo do this, and so does a simple Nginx
proxy. An attacker can then read `sogo.conf` and the passwords in it.[^sogo-advisory]

## What to do

1. Update mailcow to 2026-12c. If you run SOGo without mailcow, update SOGo and SOPE to
   5.12.15 and restart SOGo. Read the release notes first, because some login settings
   change.[^sogo-release]
2. An update does not change stolen passwords. If you set `DOVECOT_MASTER_PASS` in `mailcow.conf`, change it **after** the
   update.[^release]
3. If you cannot update now, set `SKIP_SOGO=y` in `mailcow.conf` and run
   `docker compose up -d`, then `docker compose restart`. This turns off webmail,
   calendar and contact sync, and ActiveSync. The release notes also give filter
   rules for Nginx if you need to keep SOGo on.[^release]
4. Search your logs with the commands in the SOGo advisory. An answer with status 200 means
   that a file was very probably read. In that case, or if you do not have enough logs,
   change every password in `sogo.conf`.[^sogo-advisory]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^release]: [mailcow 2026-12b release notes](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12b)
[^release-c]: [mailcow 2026-12c release notes](https://github.com/mailcow/mailcow-dockerized/releases/tag/2026-12c)
[^sogo-advisory]: [SOGo security advisory GHSA-q32f-prv7-wr9v](https://github.com/Alinto/sogo/security/advisories/GHSA-q32f-prv7-wr9v)
[^sogo-release]: [SOGo 5.12.15 release notes](https://github.com/Alinto/sogo/releases/tag/SOGo-5.12.15)
