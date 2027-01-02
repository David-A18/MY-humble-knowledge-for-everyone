---
type: News Brief
title: New York's safety law for the largest AI models starts on 1 January
description: The RAISE Act makes developers of the most powerful AI models publish reports and tell the state about serious safety incidents within 72 hours.
tags: [news, ai, regulation, ai-safety]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-27
stale_after: 2027-06-27
sources:
  - id: dfs-developers
    resource: https://www.dfs.ny.gov/digit/Frontier-Developers
    title: "New York Department of Financial Services: information for frontier developers"
  - id: dfs-public
    resource: https://www.dfs.ny.gov/digit/public-reporting
    title: "New York Department of Financial Services: AI safety and public reporting"
  - id: bill-text
    resource: https://legislation.nysenate.gov/pdf/bills/2025/S8828
    title: "New York Senate Bill S8828, amendments to the RAISE Act"
---

# New York's safety law for the largest AI models starts on 1 January

## What happened

New York's Responsible AI Safety and Education (RAISE) Act takes effect on 1 January
2027. It covers companies that develop "frontier models", the most powerful AI
models, and operate in New York. A new state office called DIGIT oversees
it.[^bill-text][^dfs-developers]

A model counts as a frontier model when its training used more than 10^26 computing
operations, including later fine-tuning by the developer.[^dfs-developers]

## Why it matters

| Who | Main duties |
| --- | --- |
| All frontier developers | Publish a transparency report with each new or substantially changed model. Report critical safety incidents to the state within 72 hours. If there is an immediate risk of death or serious injury, also tell an authority such as the police within 24 hours.[^dfs-developers] |
| Large frontier developers (more than 500 million US dollars in yearly revenue) | Also register with the state, publish a safety framework, and send a summary of the most serious risks every three months.[^dfs-developers] |

The state can ask a court to fine a large developer up to 1 million US dollars for a
first violation, and up to 3 million for later ones.[^bill-text]

For people who use AI models, the main benefit is more public information. The
reports must describe the intended uses and limits of a model. For large developers,
they must also include a summary of the risk assessments.[^dfs-developers]

## What to do

- **Most learners and teams:** nothing. Using a model through an app or an API does
  not make you a frontier developer.
- **When you choose a model:** look for its transparency report, and read the
  intended uses and limits.
- **If you see a serious incident:** members of the public can report it to the state.
  The law covers cases such as a loss of control that causes injury. It does not cover
  ordinary AI mistakes or customer complaints.[^dfs-public]
- **If you train very large models:** read the full rules and get legal advice.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^dfs-developers]: [New York Department of Financial Services: information for frontier developers](https://www.dfs.ny.gov/digit/Frontier-Developers)
[^dfs-public]: [New York Department of Financial Services: AI safety and public reporting](https://www.dfs.ny.gov/digit/public-reporting)
[^bill-text]: [New York Senate Bill S8828, amendments to the RAISE Act](https://legislation.nysenate.gov/pdf/bills/2025/S8828)
