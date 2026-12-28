---
type: News Brief
title: "HCP Terraform is back after a security incident; audit logs shrink on 28 December"
description: HashiCorp found no evidence that customer data was accessed through its platform, but auto-apply is off and extended audit logs end on 28 December.
tags: [news, security, terraform]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-03-25
sources:
  - id: hashicorp-findings
    resource: https://status.hashicorp.com/incidents/01M9W3KK98B4ENHPNQQ8FFCM7A
    title: "HCP Terraform investigation update, 17 December 2026"
  - id: hashicorp-restored
    resource: https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W
    title: "HCP Terraform incident and service restoration"
---

# HCP Terraform is back after a security incident; audit logs shrink on 28 December

## What happened

On 5 December 2026, HashiCorp detected malicious activity in its internal build
systems that exposed internal automation credentials. It also saw possible
malicious use of API tokens belonging to a small number of HCP Terraform
customers, and told those customers.[^hashicorp-findings] HCP Terraform was
suspended from 9 December and fully restored on 15 December.[^hashicorp-restored]

On 17 December, HashiCorp said its investigation into customer data access was
complete. It found no evidence that customer data was accessed through a
compromise of the platform. It concluded that the customer tokens were used
within their existing permissions.[^hashicorp-findings] It also found no
evidence that any published release was compromised.[^hashicorp-restored]

## Why it matters

Two things changed for everyone who uses HCP Terraform:

- **Auto-apply was turned off** on all runs and workspaces. Pipelines that
  relied on it wait for approval until you turn it on again.[^hashicorp-restored]
- **Extended audit logs end on 28 December 2026.** Standard and Premium customers
  can see records back to 26 November until then. After that, retention returns
  to 14 days.[^hashicorp-restored]

## What to do

1. **Before 28 December:** if you are on the Standard or Premium tier, export
   your records with the Audit trails API.
2. Look for runs, token use, or changes that your team does not recognize. A
   stolen token can do anything its permissions allow.
3. Replace API tokens that you cannot account for, and give each new one only
   the access it needs.
4. Turn auto-apply back on one workspace at a time, after you review its next
   plan.

## Related links

- [Terraform state management](../../../terraform/fundamentals/state-management.md)
- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^hashicorp-findings]: [HCP Terraform investigation update, 17 December 2026](https://status.hashicorp.com/incidents/01M9W3KK98B4ENHPNQQ8FFCM7A)
[^hashicorp-restored]: [HCP Terraform incident and service restoration](https://status.hashicorp.com/incidents/01M9DS6RZCX399J3JDHHHVJ65W)
