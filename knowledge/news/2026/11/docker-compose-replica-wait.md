---
type: News Brief
title: Docker Compose fixes readiness checks for scaled services
description: Compose 5.8.1 checks every replica before startup or completion waits succeed.
tags: [news, docker, docker-compose, devops]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-11-30
stale_after: 2027-02-28
sources:
  - id: compose-release
    title: Docker Compose 5.8.1 release notes
    resource: https://github.com/docker/compose/releases/tag/v5.8.1
  - id: replica-wait
    title: Upstream Compose fix for waiting on every replica
    resource: https://github.com/docker/compose/pull/14523
---

# Docker Compose fixes readiness checks for scaled services

## What happened

Docker Compose 5.8.1, released on 27 November 2026, fixes
`docker compose up --wait` and dependencies configured with
`service_completed_successfully`. The corresponding condition now
has to be met by every replica of a scaled service.[^compose-release][^replica-wait]

## Why it matters

A CI job that starts a scaled service can now wait for the slow replica
before it proceeds. For a scaled one-off service used as a completion
dependency, every replica has to exit successfully. A nonzero exit
from any replica fails that completion wait.[^replica-wait]

## What to do

Check the Compose version in the runner that starts your test stack.
After upgrading, use a disposable project with two replicas and make
one come up later. Verify that startup waits for both replicas. If you
also use a completion dependency, test that a failed replica prevents
the dependency from succeeding.[^compose-release][^replica-wait]

## Related links

- [November 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^compose-release]: [Docker Compose 5.8.1 release notes](https://github.com/docker/compose/releases/tag/v5.8.1)
[^replica-wait]: [Upstream Compose fix](https://github.com/docker/compose/pull/14523)
