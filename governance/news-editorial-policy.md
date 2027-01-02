# News editorial policy

The [news section](../knowledge/news/index.md) publishes short, dated briefs about
developments that affect the people who use this knowledge base. This policy
sets what we cover, how we source it, and how we correct it. The format
decision is recorded in
[ADR-0006](../knowledge/decision-records/adr-0006-news-briefs.md).

## Scope

Cover a development when it changes what readers can do, must do, or should
plan for. Three areas are in scope:

| Area | Examples of what qualifies |
| --- | --- |
| Artificial intelligence | New model capabilities or availability, AI regulation, safety incidents, AI tools, agent skills, and meaningful releases from open-source AI repositories. |
| Technology | Major releases, end-of-life dates, security vulnerabilities with wide impact, cloud and platform changes, and standards. |
| Economy | Technology jobs and skills demand, interest-rate or inflation decisions that change infrastructure budgets, cloud pricing, trade rules affecting hardware, and major industry funding shifts. |

Out of scope: rumors, unconfirmed leaks, stock tips, product promotion,
celebrity news, and partisan political commentary.

## Cadence

Publish a weekly roundup with a small number of briefs that pass the scope test.
Covering fewer items well is better than covering everything. A significant
event, such as a critical vulnerability, can get its own brief between
roundups.

## Scheduled collection and drafting

The [Draft tech news workflow](../.github/workflows/draft-tech-news.yml) is
scheduled for **09:15 Europe/Madrid** and **12:15 America/New_York** each day.
Those time zones keep both runs aligned to local time across DST changes.
A manual discovery run checks the sources without model calls or repository
writes. [GitHub schedule reference](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#onschedule)

The [collector](../scripts/draft-tech-news.py) reads the official releases for
Codex, Claude Code, MCP SDKs, Vercel Skills, Transformers, Kubernetes,
Terraform, and Docker Compose. It checks the release timestamp and resolves
the tag to an upstream commit. The commit corroborates the release identity.
The official release notes carry the factual claims, and can still require
additional upstream evidence during review. The collector uses a 36-hour
lookback and checks up to 24 release records per project so prereleases on
the first page are less likely to hide a stable release. It skips releases
already cited in News and drafts up to two briefs when the evidence warrants
coverage.
[GitHub Releases API](https://docs.github.com/en/rest/releases/releases)

- Configure the repository Actions secret `OPENAI_API_KEY` to enable drafting.
  Set `NEWS_MODEL` only if you need a different JSON-capable model. The default
  is `gpt-5-mini`. Only public release notes go to the model.
  [OpenAI model reference](https://developers.openai.com/api/docs/models/gpt-5-mini)
- The workflow opens a PR against `develop`. Either allow repository Actions to
  create PRs and approve the resulting workflow runs, or configure the optional
  `NEWS_PR_TOKEN` with repository-scoped Contents and Pull Requests write
  permissions. Review the automation PR against the primary sources before
  merging. Publish through the existing release process to `main`.
  [GitHub token behavior](https://docs.github.com/en/actions/concepts/security/github_token)
- A run with zero qualifying items opens no PR. If an earlier news PR awaits
  review, the next run leaves that PR intact.
- The task writes dated `News Brief` Markdown, updates the news indexes and
  rebuilds the catalog. The website receives the same content format as it
  does for a manually written brief.
- [Editorial prompt](news-automation-instructions.md)

### Verify a release before publishing

1. Open the maintainer's release record and confirm the project, tag,
   release date, and whether the release is a preview. Compare the tag
   with the commit recorded by the collector.
   [GitHub Releases API](https://docs.github.com/en/rest/releases/releases#list-releases)
   [GitHub Commits API](https://docs.github.com/en/rest/commits/commits#get-a-commit)
2. Match each claim about behavior or availability to the release notes
   or the vendor's version-specific docs. Check the affected versions,
   default settings, and prerequisites when they change the reader's next
   step. Use the tagged commit to check release identity.
3. If official sources disagree about a material claim, check their
   versions and publication dates. Narrow the wording to what the sources
   support or leave the brief in draft until the discrepancy is resolved.
4. Check that the cited evidence appears beside the claims in the Markdown.
   Open the monthly index and verify that the catalog includes the brief
   before publishing it through the release process.

### Check for a missed news run

Open the [workflow history](https://github.com/David-A18/MY-humble-knowledge-for-everyone/actions/workflows/draft-tech-news.yml)
and look for the Spain morning or US Eastern midday run title. Titles identify
the configured schedule that triggered the run. GitHub can delay scheduled jobs
and may drop them during heavy load. If a scheduled run is missing, a manual
discovery run can check releases within the collector's lookback window.
Check the run summary for the operating mode and the discovery step logs
for candidates.
[GitHub schedule event reference](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

## Writing a brief

Use the [news brief template](../knowledge/templates/news-brief-template.md):

1. **What happened**: two or three plain sentences with the date and who acted.
2. **Why it matters**: the concrete effect on readers.
3. **What to do**: a next step, or "no action needed".
4. **Sources**: the primary source first (the official announcement, filing,
   regulator, or project page), then one reputable report if useful.

## Sourcing and licensing

- Prefer primary sources: official announcements, release notes, regulators,
  central banks, standards bodies, and statistics offices.
- Use reputable news organizations only to add context, and say when a claim
  comes from one outlet.
- Summarize in your own words. Do not copy articles, headlines verbatim beyond
  a short quote, images, or video. Link to them instead.
- New source domains must be added to the
  [domain allowlist](policy/allowed-link-domains.txt) in the same pull request,
  so a maintainer reviews them.

## Neutrality

Report what happened and its effects without taking political sides. For
economic or policy news, give the facts and the official reasoning, and
attribute forecasts to whoever made them.

## Freshness and corrections

- Set `stale_after` to when the brief stops being useful, usually three to
  six months after `published`.
- Fix a factual error in a new commit, and add a dated **Correction** note to the
  brief that says what changed.
- When a later event overturns a brief, mark it `deprecated` and link to the
  newer brief.

## Critical alerts

A brief can carry `alert: critical` when readers should know about it right
away, not at the next weekly roundup. The website shows these briefs as a
notice that pops up on every page until the alert ends. Use it rarely, for
example:

- a security vulnerability with wide impact that needs patching now;
- a change at a major technology company or AI lab that changes the tools,
  models, or plans readers depend on;
- a release or regulation that takes effect within days.

Rules:

- Only `critical` is allowed. The validator rejects any other value.
- The alert ends at `alert_until` if set, otherwise at `stale_after`. Keep it
  short: days or a few weeks, not months.
- The same sourcing rules apply. Never mark a rumor or an unconfirmed report
  critical.
- When the event is over or overturned, remove the alert in a new commit.

## Review

Every brief goes through the [repository gate](../.github/workflows/repository-gate.yml)
and the [content policy](content-policy.md). A brief from a contributor also
needs a maintainer review before it merges.

### Briefs published by the scheduled task

Since 2 January 2027, at the maintainer's request, a scheduled task on the
maintainer's computer researches, writes, and publishes briefs up to three times
a day. Another task does the same once a day for
[community AI projects](../knowledge/ai/community-projects/index.md). No person
reads these pages before they go live, so the tasks work within limits:

- They publish only news and community project pages, and never delete a page.
- Every claim needs a primary source that the task opened. Every link on the
  page must open just before publishing, and again in the repository gate.
- They use only domains already on the allowlist. A maintainer approves each
  new domain.
- They never set `alert` and never decide how urgent a brief is. The website
  shows "Not rated yet" until a maintainer adds a label.
- A project needs at least 5,000 GitHub stars, a licence, a change in the last
  90 days, and proof of use besides its stars.
- Pages keep `status: draft` until a person has reviewed them.

If one of these checks fails, nothing is published and the maintainer is told.
