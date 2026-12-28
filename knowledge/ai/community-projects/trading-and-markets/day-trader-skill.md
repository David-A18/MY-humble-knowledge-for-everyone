---
type: "How-to Guide"
title: "Day Trader skill: practise a trading plan with Claude"
description: "Eleven Claude skills that scan charts, read news, test a plan and check risk, on a practice account by default. What each does, how to install them, and why to be careful."
tags: [ai, community-projects, finance, agent-skills, claude-code]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/Jakeschincariol/day-trader-skill
    title: "Jakeschincariol/day-trader-skill repository and README"
---

# Day Trader skill: practise a trading plan with Claude

The Day Trader skill gives Claude a step-by-step routine for a trade: find it, check the news, plan the exit, test it, and size the risk. It uses a practice account by default and never sends an order without your yes. Its own README says that most people who day trade lose money, and nothing on this page is financial advice.

## Who made it

| | |
| --- | --- |
| Project | [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) |
| Made by | Jake Schincariol |
| Licence | MIT |

## What is inside

| Skill | What it does |
| --- | --- |
| `/trader-scanner` | Looks for chart patterns across thousands of stocks |
| `/trader-news` | Follows news on the stocks you watch |
| `/trader-entry`, `/trader-exit` | Write down when to get in and out |
| `/trader-timemachine` | Replays the plan 10,000 times on recent price movements |
| `/trader-budget`, `/trader-risk` | Work out the size, then pass or block the plan against your limits |
| `/trader-broker` | Shows the order and asks for your yes |
| `/trader-alerts` | Tells you when a price or time is reached |
| `/trader-analyst` | Sums up what changed in earnings reports |
| `/trader-pelosi` | Follows published share trades by members of the US Congress |

## How to use it

In Claude Code:

```text
/plugin marketplace add Jakeschincariol/day-trader-skill
/plugin install day-trader-skill@day-trader-skill
```

What it does: adds the project as a plugin source and installs the eleven skills. Their names then start with `/day-trader-skill:`.

You need Python 3.8 or later, and no other packages. To read US company filings, the tools ask you to identify yourself with a name and email address, which are sent to the regulator's website with each request.[^repo]

Stay on the practice account. Keep your broker connection on "Needs approval" in Claude, as the README says, so that every order asks you twice.

## The best lesson in it

The README follows one real example, a Tesla trade that looked good on the chart:[^repo]

| Result of 10,000 replays | Share |
| --- | ---: |
| Reached the target first | 29.4% |
| Reached the stop first | 25.5% |
| Neither by the end of the day | 45.1% |

On the 59 real days before it, the same rule was used 33 times: 13 reached the target, 15 the stop, and 5 neither. The tool's own verdict was that this is close to a coin flip.

That is the real value here: a good-looking chart can be worth nothing, and you can find out before risking money.

## Before you use it

- A replay mixes recent movements. It is not a prediction, and it cannot include news that has not happened.
- The free price data is unofficial and can arrive late. Do not use it to time real orders.
- Fees, taxes and the gap between the shown price and the real one make results worse.
- In many countries day trading has special rules. Check yours, and speak to a licensed adviser before using real money.

## What people say

No independent test was found. The project's issue list holds mostly questions and commands typed by mistake, not reviews, so its popularity says little about results.

## Evidence and limits

This page was written from the repository and its README, read on 25 December 2026. Nothing was installed, and no trade was made. All figures come from the author's example.

## Related links

- [Kronos: an AI model for price charts](kronos.md)
- [How to write a good agent skill](../agent-skills-and-rules/skill-anatomy.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to trading and markets](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [Jakeschincariol/day-trader-skill repository and README](https://github.com/Jakeschincariol/day-trader-skill)
