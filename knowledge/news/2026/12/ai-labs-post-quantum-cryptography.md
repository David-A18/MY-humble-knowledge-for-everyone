---
type: News Brief
title: AI labs find weaknesses in current cryptography and urge a faster post-quantum move
description: Anthropic and OpenAI say unreleased models helped find weaknesses in some cryptography used on the internet; US agencies ask organizations to speed up migration.
tags: [news, security, cryptography]
status: deprecated
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-24
stale_after: 2027-06-24
sources:
  - id: cisa-statement
    resource: https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
    title: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities
  - id: labs-statement
    resource: https://www.anthropic.com/news/joint-statement-cryptography
    title: Joint statement from Anthropic and OpenAI on recent advances in cryptography
  - id: industry-statement
    resource: https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
    title: Joint statement on transition to post-quantum cryptography
---

# AI labs find weaknesses in current cryptography and urge a faster post-quantum move

> [!NOTE]
> This brief is out of date. On 30 December 2026, US agencies named the affected
> algorithms and NIST published new dates. Read
> [the January brief](../../2027/01/us-agencies-name-cryptography-to-replace.md).

## What happened

Anthropic and OpenAI said that, while testing unreleased AI models, their
researchers separately found weaknesses in some of the cryptography that
protects the internet. They have not published the methods.[^labs-statement]

On 2 December 2026, three US government bodies, including CISA and the NSA,
said the discoveries do not present an immediate and widespread threat, but
that digital infrastructure should be upgraded quickly.[^cisa-statement]
Amazon, Apple, Cloudflare, Google, Meta, Microsoft, and Oracle joined the two
labs in supporting a faster move to the post-quantum standards from the US
standards body NIST.[^industry-statement]

## Why it matters

Post-quantum cryptography uses different mathematics, chosen to resist future
quantum computers. The labs say their findings do not affect the NIST
post-quantum standards. They now aim to finish migrating their own systems in
the first half of 2027, instead of several years out.[^labs-statement]

The public statements do not name the affected algorithms, so treat any claim
that a specific one is "broken" with care.

## What to do

- List where you use cryptography: TLS, SSH, VPNs, code signing, certificates,
  and stored encrypted data.
- Ask your cloud, network, and software suppliers when they will support the
  NIST post-quantum standards.
- Put long-lived secrets first. Data copied today could be decrypted later.
- Do not replace algorithms by hand. Use supported releases of the libraries
  and services you already run.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^cisa-statement]: [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
[^labs-statement]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography)
[^industry-statement]: [Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
