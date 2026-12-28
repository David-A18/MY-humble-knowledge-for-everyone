---
type: News Brief
title: "Microsoft explains the Azure Storage outage: its own security scan"
description: An internal security scan triggered an old software defect on 13 December and affected storage in 57 Azure regions; Microsoft found no attack.
tags: [news, cloud, azure]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-04-30
sources:
  - id: azure-review
    resource: https://azure.status.microsoft/en-us/status/history/
    title: "Azure status history, post incident review YG6T-SK8"
---

# Microsoft explains the Azure Storage outage: its own security scan

## What happened

On 13 December 2026 at 17:20 UTC, part of Azure Storage began to fail in many
regions at once. Microsoft restored more than 99.9 percent of the affected data
access by 04:30 UTC on 14 December, and the rest by 11:55 UTC. It says stored
data was not at risk of being lost.[^azure-review]

Microsoft's review says that one of its own authorized security scans triggered
an old defect in the software that manages each server. Servers then went
offline as a safety measure. Microsoft found no evidence of malicious
activity.[^azure-review]

## Why it matters

The outage touched 57 public regions, although no more than 10 percent of the
storage nodes in any one region were affected. Services that depend on storage,
such as virtual machines and databases, had problems
too.[^azure-review] A plan that only covers the loss of one region may not cover
an event like this.

The cause is also a lesson for any team. The scan did not count as a software
deployment, so it did not follow the usual gradual rollout. Microsoft now rolls
out security scans in stages, and expects to finish the permanent fix in April
2027.[^azure-review]

## What to do

1. If you use Azure, find your services in the review, under tracking ID
   YG6T-SK8, and compare the times with your own alerts.
2. Test that you can restore important data from a backup that does not depend
   on the same storage service.
3. Roll out scans, scripts, and configuration changes in small steps, the same
   way you roll out code.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^azure-review]: [Azure status history, post incident review YG6T-SK8](https://azure.status.microsoft/en-us/status/history/)
