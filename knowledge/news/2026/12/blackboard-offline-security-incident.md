---
type: News Brief
title: Blackboard is back for most customers after a worldwide security shutdown
description: Blackboard LMS went offline on 26 December after unauthorized access through a single sign-on problem, and it returned for most customers on 28 December.
tags: [news, security, cloud, education]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: blackboard-status
    resource: https://status.blackboard.com/incidents/c35ypdd8l8zq
    title: "Blackboard LMS service interruption, global"
  - id: blackboard-updates
    resource: https://www.blackboard.com/outage-updates
    title: "Blackboard outage updates"
---

# Blackboard is back for most customers after a worldwide security shutdown

## What happened

On 26 December 2026, Blackboard took Blackboard LMS offline worldwide because of a
security incident. Many universities use this system for courses and
exams.[^blackboard-status]

**Update, 28 December, 13:35 UTC:** the service is back for all customers except the
small number that were directly affected.[^blackboard-status] The company says that
someone got into a limited number of customer systems through a configuration problem in
single sign-on (SSO), the feature that lets people log in with their school
account.[^blackboard-updates]

**Update, 29 December:** Blackboard says that the attacker got into the systems of seven
customers: two in Spain, and one each in Bahrain, France, the Netherlands, the United
Kingdom, and Ireland. The attacker used several methods, including forged single sign-on
logins. Some other customers still have to change their settings before everything
works.[^blackboard-updates]

## Why it matters

Data from the seven institutions may have been accessed. Blackboard has contacted them, and
says it has no evidence that other customers' data was accessed. It also says that course
content, grades, and exam work were not deleted or changed by the shutdown. An outside
security company is still investigating.[^blackboard-updates]

For people who build or run systems, there are two lessons. A small SSO setting can open
a whole system. And a provider may turn a service off on purpose to limit damage, so a
recovery plan needs to cover that case too.

## What to do

- **Students and teachers:** follow messages from your own institution about exams
  and deadlines. Keep local copies of important work.
- **Everyone who uses Blackboard:** be careful with messages about the incident that ask
  for a password, a code, or a payment. Go to your institution's website yourself.
- **Administrators:** if SSO does not work, update your SAML settings. Your identity
  provider must sign both the SAML response and the SAML assertion. Do not loosen these
  settings to fix a login problem. Turn on multi-factor authentication, first for
  administrators.[^blackboard-updates]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^blackboard-status]: [Blackboard LMS service interruption, global](https://status.blackboard.com/incidents/c35ypdd8l8zq)
[^blackboard-updates]: [Blackboard outage updates](https://www.blackboard.com/outage-updates)
