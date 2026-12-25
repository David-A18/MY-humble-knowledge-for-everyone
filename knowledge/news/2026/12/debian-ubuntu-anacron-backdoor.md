---
type: News Brief
title: Hidden backdoor found in the anacron package for Debian and Ubuntu 26.10
description: A backdoor sat in anacron for about a year; Ubuntu 26.10 and Debian testing or unstable need an update, while Debian stable and Ubuntu LTS are not affected.
tags: [news, security, linux, supply-chain]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-25
stale_after: 2027-03-25
sources:
  - id: google-report
    resource: https://www.openwall.com/lists/oss-security/2026/12/24/12
    title: "Backdoor in upstream anacron since Dec 2025"
  - id: ubuntu-cve
    resource: https://ubuntu.com/security/CVE-2026-159651
    title: "Ubuntu: CVE-2026-159651"
  - id: debian-tracker
    resource: https://security-tracker.debian.org/tracker/CVE-2026-159651
    title: "Debian security tracker: CVE-2026-159651"
---

# Hidden backdoor found in the anacron package for Debian and Ubuntu 26.10

## What happened

On 24 December 2026, Google Security published details of a backdoor in anacron,
a tool that runs scheduled jobs on Linux. It was hidden inside a change that
added a real feature: checking the hashes of job files.[^google-report] Debian
and Ubuntu have both released fixed packages.[^debian-tracker][^ubuntu-cve]

The flaw is CVE-2026-159651. It affects versions 2.3-46 to 2.3-53.

| System | Status |
| --- | --- |
| Ubuntu 26.10 | Affected; fixed in 2.3-50ubuntu1.1[^ubuntu-cve] |
| Ubuntu LTS releases | Not affected[^ubuntu-cve] |
| Debian testing and unstable | Were affected; fixed in 2.3-53.1[^debian-tracker] |
| Debian 12 and 13 | Not affected[^debian-tracker] |

## Why it matters

The backdoor looks for a special file in `/tmp`. If the content matches one exact
hash, anacron runs it as root, the account with full control. Google does not
know what that content is.[^google-report]

This limits the danger: an attacker generally needs local access, and perhaps
only the author knows the matching content.[^ubuntu-cve] The bigger lesson is
about trust. The code came through the normal package process, not through a
fake download.

## What to do

1. Check your version with `dpkg -l anacron`. Include desktops, test machines,
   and container images built from Debian testing or unstable.
2. Install the update with your normal system upgrade. Do not install Debian
   unstable packages on Ubuntu.
3. If an affected machine is shared or holds important secrets, review who had
   local access. An update removes the backdoor, but not anything that was
   installed through it.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^google-report]: [Backdoor in upstream anacron since Dec 2025](https://www.openwall.com/lists/oss-security/2026/12/24/12)
[^ubuntu-cve]: [Ubuntu: CVE-2026-159651](https://ubuntu.com/security/CVE-2026-159651)
[^debian-tracker]: [Debian security tracker: CVE-2026-159651](https://security-tracker.debian.org/tracker/CVE-2026-159651)
