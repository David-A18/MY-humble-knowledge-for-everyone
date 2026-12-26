---
type: News Brief
title: US Congress passes a bill to tighten AI chip exports, including cloud access
description: The bill would restrict data center AI chips and chipmaking tools for China and other countries, and require licenses for some remote access; it was not yet law on 25 December.
tags: [news, economy, regulation, semiconductors]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-03-25
sources:
  - id: bill-text
    resource: https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm
    title: "S. 6088, Export Controls Modernization Act of 2026 (enrolled bill)"
  - id: house-committee
    resource: https://foreignaffairs.house.gov/news/press-releases/chairman-mast-applauds-house-passage-of-the-export-controls-modernization-act-of-2026
    title: "House Foreign Affairs Committee statement, 21 December 2026"
---

# US Congress passes a bill to tighten AI chip exports, including cloud access

## What happened

On 21 December 2026, the US House of Representatives passed the Export Controls
Modernization Act by 331 votes to 0.[^house-committee] Both chambers have now
approved the same text, and it goes to the president. We found no official record
that it had been signed by 25 December, so the rules below are not yet
law.

## Why it matters

If it becomes law, the bill would do the following:

| Area | What the bill says |
| --- | --- |
| Data center AI chips | A license is needed to send them to China and other listed countries, or to companies based there. Licenses for the most powerful chips to those countries must be refused.[^bill-text] |
| Cloud access | Within 60 days, new rules must require a license when people or companies from those countries use enough of these chips remotely.[^bill-text] |
| Exported chips | Within one year, exported chips need a way to verify that they were not illegally sent elsewhere.[^bill-text] |
| Chipmaking tools | Within 150 days, with one possible extension of up to 90 days, new US controls apply. They can extend to tools made in allied countries that do not adopt similar rules.[^bill-text] |

The cloud rule matters most for people who run or rent GPU capacity. The amount
of computing that needs a license is not set yet; the US Commerce Department
would decide it.[^bill-text] Chips that are not designed or marketed for data
centers are outside the chip rules.[^bill-text]

## What to do

- Most learners and teams need to do nothing now.
- If you sell or host GPU capacity, check whether you know where your customers
  and their parent companies are based.
- If you buy hardware or cloud capacity through several countries, ask your
  provider how it plans to handle the new rules. Get legal advice before you
  change contracts.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^bill-text]: [S. 6088, Export Controls Modernization Act of 2026 (enrolled bill)](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)
[^house-committee]: [House Foreign Affairs Committee statement, 21 December 2026](https://foreignaffairs.house.gov/news/press-releases/chairman-mast-applauds-house-passage-of-the-export-controls-modernization-act-of-2026)
