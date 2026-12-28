---
type: News Brief
title: MongoDB Ops Manager flaw lets strangers reset the main administrator password
description: A critical flaw in self-hosted MongoDB Ops Manager can give an attacker full control without a login, and versions 8.0.29 and 9.0.3 fix it.
tags: [news, security, vulnerability, databases, mongodb]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: cve-record
    resource: https://www.cve.org/CVERecord?id=CVE-2026-155101
    title: "CVE record for CVE-2026-155101, published by MongoDB"
  - id: release-notes
    resource: https://www.mongodb.com/docs/ops-manager/current/release-notes/application/
    title: "MongoDB Ops Manager release notes"
  - id: configuration
    resource: https://www.mongodb.com/docs/ops-manager/current/reference/configuration/
    title: "MongoDB Ops Manager configuration settings"
---

# MongoDB Ops Manager flaw lets strangers reset the main administrator password

## What happened

On 22 December 2026, MongoDB published CVE-2026-155101, a critical flaw in Ops
Manager. This is the tool that companies install on their own servers to manage
MongoDB databases. The severity score is 9.8 out of 10.[^cve-record]

The password reset feature handles uppercase and lowercase letters incorrectly.
Someone without a login can set the password of another local account, including
the Global Owner, the account with full control. It works when self-registration
is on, which is the default.[^cve-record]

| Series | Affected | Fixed in |
| --- | --- | --- |
| 9.0 | 9.0.0 to 9.0.2 | 9.0.3 |
| 8.0 | 8.0.0 to 8.0.28 | 8.0.29 |

Both fixed versions came out on 3 December, before the flaw was made
public.[^cve-record][^release-notes]

## Why it matters

An attacker who takes over Ops Manager could read and change data in every
organization and project it manages.[^cve-record]

If you updated after 3 December, you may already have the fix. If you wait for
security news before you update, you may have missed it.

## What to do

1. Check your Ops Manager version. If it is in the table, install 9.0.3 or 8.0.29,
   or a later version.
2. Until then, block access to Ops Manager from the internet. The setting
   `mms.user.invitationOnly` limits registration to invited
   people.[^configuration] The CVE record does not list it as a workaround, so do
   not use it in place of the update.
3. Look for password resets and new accounts that you do not recognize, above all
   for the Global Owner.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^cve-record]: [CVE record for CVE-2026-155101, published by MongoDB](https://www.cve.org/CVERecord?id=CVE-2026-155101)
[^release-notes]: [MongoDB Ops Manager release notes](https://www.mongodb.com/docs/ops-manager/current/release-notes/application/)
[^configuration]: [MongoDB Ops Manager configuration settings](https://www.mongodb.com/docs/ops-manager/current/reference/configuration/)
