---
type: News Brief
title: Adminer flaw lets strangers run code from the login page
description: A critical flaw in the Adminer database tool affects versions up to 6.3.3, including older Docker images, and version 6.3.4 fixes it.
tags: [news, security, vulnerability, databases, docker]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-27
stale_after: 2027-03-27
sources:
  - id: advisory
    resource: https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p
    title: "Adminer security advisory GHSA-ppcf-545x-q33p"
  - id: release
    resource: https://github.com/vrana/adminer/releases/tag/v6.3.4
    title: "Adminer 6.3.4 release notes"
  - id: docker-image
    resource: https://github.com/docker-library/official-images/blob/master/library/adminer
    title: "Docker Official Images: list of Adminer tags"
---

# Adminer flaw lets strangers run code from the login page

## What happened

On 25 December 2026, the Adminer project released version 6.3.4. Adminer is a small
web tool for managing databases, and it is often run as a Docker container. The
release fixes a critical flaw with a severity score of 9.8 out of
10.[^advisory][^release]

Someone who can open the login page can run code on the web server. They do not need
an account. All versions up to 6.3.3 are affected.[^advisory]

The advisory says that the official Docker image was affected too. When we checked
on 27 December, the `latest` and `6` tags pointed to 6.3.4. The `5` tag still
pointed to 5.5.1, which is in the affected range.[^advisory][^docker-image]

## Why it matters

The advisory includes a working example of the attack, so others can copy it. The
flaw is in the PostgreSQL connection code, but the visitor chooses which server
Adminer connects to. You can be affected even if you only use Adminer with
MySQL.[^advisory]

A Docker container does not update itself. If you started one before the image was
updated, it still runs the old version.

## What to do

1. Update to 6.3.4 or later. With Docker, pull the image again **and** recreate the
   container. Then check the version that Adminer shows on its page.
2. If you use the `5` tag, move to `6.3.4`.
3. Do not leave Adminer open to the internet. Remove it when you do not need it.
4. If you cannot update now, the advisory suggests putting HTTP authentication in
   front of Adminer. Its author has not tested this. The `login-ip` plugin does
   **not** stop the attack.[^advisory]
5. Search your access logs for requests where `db=` contains `%00` and the user name
   contains `sslkey`. The advisory lists these as signs of an
   attack.[^advisory]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^advisory]: [Adminer security advisory GHSA-ppcf-545x-q33p](https://github.com/vrana/adminer/security/advisories/GHSA-ppcf-545x-q33p)
[^release]: [Adminer 6.3.4 release notes](https://github.com/vrana/adminer/releases/tag/v6.3.4)
[^docker-image]: [Docker Official Images: list of Adminer tags](https://github.com/docker-library/official-images/blob/master/library/adminer)
