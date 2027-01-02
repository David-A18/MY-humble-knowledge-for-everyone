---
type: News Brief
title: Flaw in the Nu Html Checker lets strangers run commands on servers that host it
description: Attackers use a critical flaw in the HTML checker when it runs as a web service, and version 26.12.22 fixes it; normal command-line use is not affected.
tags: [news, security, vulnerability, docker, web]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-29
stale_after: 2027-03-29
sources:
  - id: advisory
    resource: https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr
    title: "Nu Html Checker security advisory GHSA-h42g-x9f9-rgvr"
  - id: cisa-alert
    resource: https://www.cisa.gov/news-events/alerts/2026/12/29/cisa-adds-four-known-exploited-vulnerabilities-catalog
    title: "CISA adds four known exploited vulnerabilities, 29 December 2026"
  - id: readme
    resource: https://github.com/validator/validator
    title: "Nu Html Checker project page"
---

# Flaw in the Nu Html Checker lets strangers run commands on servers that host it

## What happened

The Nu Html Checker, also called `vnu`, is a free tool that finds mistakes in HTML, CSS,
and SVG. On 22 December 2026, the project published a critical flaw, CVE-2026-161211, and
fixed it in version 26.12.22.[^advisory]

On 29 December, CISA, the US cybersecurity agency, added the flaw to its list of flaws
that attackers already use.[^cisa-alert]

## Why it matters

The risk depends on how you run the checker:[^advisory]

| How you use it | Affected? |
| --- | --- |
| Your own web service: the Docker image, `vnu.war`, or the built-in web server | Yes. Anyone who can send it a request can run commands and read files on the server, without an account. |
| Command line, for example `java -jar vnu.jar` in a build pipeline | Not by itself. It is affected if your system passes schema addresses from strangers to it. |
| The `nu.validator:validator` Maven package with its standard Saxon-HE library | Partly. Commands are blocked, but files can still be read. |

The Docker image accepts connections on all network addresses by default.[^readme] A
checker that you started once for a test can still be running and open to others.

## What to do

1. Look for a checker that runs as a service, also on test servers. It normally uses
   port 8888.
2. Update to 26.12.22 or later. With Docker, pull
   `ghcr.io/validator/validator:latest` again **and** recreate the container. Do not use
   the older numbered tags.
3. If you cannot update now, allow only people you trust to reach the service. The
   advisory also describes a filter for a reverse proxy.[^advisory]
4. If strangers could reach your service, treat the server as possibly compromised.
   Search the access logs for `schema` or `preset` values that you do not recognize, and
   change every password or key that the checker's user could read. Most access logs do
   not show data sent with POST, so a clean log is not proof.[^advisory]

If you only use the command line, update at your next normal maintenance.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^advisory]: [Nu Html Checker security advisory GHSA-h42g-x9f9-rgvr](https://github.com/validator/validator/security/advisories/GHSA-h42g-x9f9-rgvr)
[^cisa-alert]: [CISA adds four known exploited vulnerabilities, 29 December 2026](https://www.cisa.gov/news-events/alerts/2026/12/29/cisa-adds-four-known-exploited-vulnerabilities-catalog)
[^readme]: [Nu Html Checker project page](https://github.com/validator/validator)
