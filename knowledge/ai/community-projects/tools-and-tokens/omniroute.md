---
type: "How-to Guide"
title: "OmniRoute: one address for many AI providers"
description: "OmniRoute is a self-hosted gateway that sends requests to many AI providers and falls back when one fails. How to start, what its free-token figure means, and safe settings."
tags: [ai, community-projects, llm-gateway, tokens, self-hosted]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: repo
    resource: https://github.com/cheaper-inference/OmniRoute
    title: "cheaper-inference/OmniRoute repository and README"
  - id: tiers
    resource: https://github.com/cheaper-inference/OmniRoute/blob/main/docs/reference/FREE_TIERS.md
    title: "OmniRoute free tiers reference"
  - id: check
    resource: https://pawelmiech.com/ai/claude-code/llm/fact-check/2026/12/15/omniroute-1-6-billion-free-tokens.html
    title: "Paweł Miech, fact check of OmniRoute, 15 December 2026"
  - id: issue-free
    resource: https://github.com/cheaper-inference/OmniRoute/issues/14238
    title: "Issue 14238 on the free-tier headline"
  - id: issue-first
    resource: https://github.com/cheaper-inference/OmniRoute/issues/15059
    title: "Issue 15059 on the first run"
  - id: issue-ban
    resource: https://github.com/cheaper-inference/OmniRoute/issues/19223
    title: "Issue 19223 on account suspensions"
---

# OmniRoute: one address for many AI providers

OmniRoute is a program you run yourself. Your AI tools talk to one local address, and it passes each request to a provider you have set up, switching to another when one fails or runs out. It does not give you free tokens of its own: they come from the providers, under their terms.

## Who made it

| | |
| --- | --- |
| Project | [cheaper-inference/OmniRoute](https://github.com/cheaper-inference/OmniRoute) |
| Made by | Diego Souza and contributors. The README credits [9router](https://github.com/decolua/9router) as the project it grew from |
| Licence | MIT |

## How to start

You need a current Node.js version. The README lists 22.22.2 or later in the 22 series, or 24 to 26.[^repo]

```bash
npm install -g omniroute
omniroute
```

What it does: installs and starts the gateway. Its dashboard opens at `http://localhost:20128`.

1. Set a password in the dashboard.
2. Connect a provider with an API key you are allowed to use this way.
3. Create an OmniRoute key.
4. In your AI tool, set the address to `http://localhost:20128/v1` and use that key.

Two features are useful whatever you pay: automatic fallback, and a record of what each provider has left.

## What the free-token figure means

The README leads with about 11.8 billion free tokens a month, marked with an asterisk. The project's own reference page explains it:[^tiers]

| Figure | What it counts |
| --- | --- |
| About 11.8 billion | Every row in the catalogue, including offers that have ended. The project says 94.2% of it is offers that no longer exist |
| About 135 million | Each current shared allowance once. The project calls this the real figure |

The same page says an earlier claim of 1.62 billion was wrong. Publishing that correction is to the project's credit. Even the lower figure assumes one account at each of dozens of providers.

## What people say

- **Paweł Miech**, who checked the claims in December 2026, found that almost all of the headline was ended offers, and that free requests are usually answered by models other than Claude.[^check]
- **A user on a clean install** reported that with no keys set up, the default route did not answer, and that most free providers needed a sign-up first.[^issue-free] The project confirmed a similar report about the first run,[^issue-first] and the README now says a fresh install may have no working route.
- **A report of suspended accounts.** One issue says Google suspended users who sent their Antigravity or Gemini sign-in through the gateway.[^issue-ban]

## Safe settings

1. **Use API keys only.** Do not route the sign-in from a personal subscription through a gateway. That is the case in the suspension report above.
2. **Turn on `excludeTosAvoid` yourself.** It keeps automatic routing away from providers whose terms the project marks "avoid". Its documents disagree on whether this is on by default.
3. **Do not send private code or personal data** to a provider you have not checked. The gateway runs on your computer, but your prompts still go to whoever answers.
4. **Keep it local.** Set a password, and do not open the port to the internet.
5. **Read each provider's terms.** The project's notes are a help, not legal advice.

## When to use something else

With one or two providers, using them directly is simpler and leaves less to secure. For a company, use a gateway whose providers are covered by your own contracts.

## Evidence and limits

This page was written from the repository, its reference pages and issues, and Miech's article, read on 25 December 2026. The project changes daily, so check the figures again. Nothing was installed or tested here.

## Related links

- [Cloudflare Code Mode](cloudflare-code-mode.md)
- [colibrì: run large models at home](../models-and-training/colibri.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to tools and tokens](index.md)
- [Back to root index](../../../../README.md)

[^repo]: [cheaper-inference/OmniRoute repository and README](https://github.com/cheaper-inference/OmniRoute)
[^tiers]: [OmniRoute free tiers reference](https://github.com/cheaper-inference/OmniRoute/blob/main/docs/reference/FREE_TIERS.md)
[^check]: [Paweł Miech, fact check of OmniRoute, 15 December 2026](https://pawelmiech.com/ai/claude-code/llm/fact-check/2026/12/15/omniroute-1-6-billion-free-tokens.html)
[^issue-free]: [Issue 14238 on the free-tier headline](https://github.com/cheaper-inference/OmniRoute/issues/14238)
[^issue-first]: [Issue 15059 on the first run](https://github.com/cheaper-inference/OmniRoute/issues/15059)
[^issue-ban]: [Issue 19223 on account suspensions](https://github.com/cheaper-inference/OmniRoute/issues/19223)
