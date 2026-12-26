---
type: News Brief
title: Attackers put credential stealers in two Python AI packages, AdalFlow and PyMilvus
description: Bad versions of AdalFlow and PyMilvus on PyPI ran credential-stealing code on import, so anyone who imported them needs to act.
tags: [news, security, supply-chain, python, ai]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: adalflow-advisory
    resource: https://github.com/advisories/GHSA-6vh8-p8w5-5x5q
    title: "GitHub advisory: malicious code in adalflow"
  - id: adalflow-analysis
    resource: https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack
    title: "StepSecurity analysis of the AdalFlow releases"
  - id: milvus-advisory
    resource: https://milvus.io/blog/pymilvus-3-0-6-security-advisory.md
    title: "Milvus security advisory: PyMilvus 3.0.6 and 3.1.0rc122"
---

# Attackers put credential stealers in two Python AI packages, AdalFlow and PyMilvus

## What happened

Two Python packages used to build AI applications had malicious releases on PyPI,
the main Python package site, in the same week of December 2026.

| Package | Bad versions | Status |
| --- | --- | --- |
| AdalFlow | 1.1.5 to 1.1.13[^adalflow-advisory] | Uploaded on 24 December; removed from PyPI at about 00:00 UTC on 25 December[^adalflow-analysis] |
| PyMilvus | 3.0.6 on PyPI, and 3.1.0rc122 on TestPyPI | Published on 22 December; removed the same day. Version 3.0.7 is clean[^milvus-advisory] |

The PyMilvus code also reached people who installed from the project's `master`
branch between 07:06 and 07:25 UTC on 22 December.[^milvus-advisory]

## Why it matters

In both cases, `import` is enough to run the malicious code. It looks for AI
keys, cloud credentials, and Git credentials on your
machine.[^adalflow-analysis][^milvus-advisory]

- **AdalFlow is the more serious case.** The code sends out what it finds, can run
  commands from the attacker, and keeps running after you uninstall the package.
  StepSecurity, the security company that reported it, does not know how the
  attacker got permission to publish.[^adalflow-analysis]
- **PyMilvus** had an error in its malicious code. The project found no evidence
  that any data was sent. Other packages, such as `langchain-milvus`, may install
  PyMilvus for you.[^milvus-advisory]

Removing a package from PyPI does not remove it from your caches, internal
mirrors, or container images.[^adalflow-analysis]

## What to do

1. Search lockfiles, build logs, and container images for the versions above. Do
   not import the package to check its version.
2. **If AdalFlow 1.1.5 to 1.1.13 was imported:** treat the machine as compromised.
   Isolate it, and do not start Python or `pip` on it, because that can run the
   code again. Change every credential it could reach from a clean machine, then
   rebuild it.[^adalflow-analysis]
3. **If PyMilvus 3.0.6 or 3.1.0rc122 was installed:** move to 3.0.7 and rebuild the
   environment. If it was imported, or you are not sure, change the credentials
   too.[^milvus-advisory]
4. **For later:** pin exact versions, and wait some days before you take a new
   release. Both attacks were found within hours.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^adalflow-advisory]: [GitHub advisory: malicious code in adalflow](https://github.com/advisories/GHSA-6vh8-p8w5-5x5q)
[^adalflow-analysis]: [StepSecurity analysis of the AdalFlow releases](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack)
[^milvus-advisory]: [Milvus security advisory: PyMilvus 3.0.6 and 3.1.0rc122](https://milvus.io/blog/pymilvus-3-0-6-security-advisory.md)
