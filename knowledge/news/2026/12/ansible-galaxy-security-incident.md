---
type: News Brief
title: Ansible Galaxy is partly back after a security incident; check what you downloaded in December
description: Downloads from the public registry for Ansible collections and roles work again since 30 December, and researchers say that an attacker ran code on its servers from 7 December.
tags: [news, security, ansible, supply-chain, devops]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-29
stale_after: 2027-03-29
sources:
  - id: ansible-forum
    resource: https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041
    title: "Ansible Community Forum: Galaxy.ansible.com currently down"
  - id: importer-change
    resource: https://github.com/ansible/galaxy_ng/commit/8dc9a6bbf5febf8fc697b0b33d579ae2dc91f655
    title: "galaxy_ng commit: update importer configuration"
  - id: stepsecurity
    resource: https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure
    title: "StepSecurity: Ansible Galaxy compromise analysis"
---

# Ansible Galaxy is partly back after a security incident; check what you downloaded in December

## What happened

Ansible Galaxy is the public site where many teams download Ansible collections and
roles. It went offline on 26 December 2026. On 28 December, the Ansible community
team confirmed a security incident.[^ansible-forum]

**Update, 30 December:** Galaxy is back with limited functions. You can download
collections and roles, but nobody can upload new ones yet. The team compared everything in
the registry with stored copies and checksums, and saw no sign that files were changed. It
also cancelled all login sessions and all Galaxy API tokens. Its review is not
finished.[^ansible-forum]

The team has not published the cause. The security company StepSecurity studied
public evidence and says that an attacker uploaded special collections on 7 December.
They ran code on Galaxy's own servers and tried to read its
credentials. StepSecurity also mentions press reports that the attacker got cloud access
keys and administrator credentials; the Ansible team's post does not confirm
this.[^stepsecurity][^ansible-forum] On 27 December, the project turned off a documentation
step in the import process, which StepSecurity says was the way
in.[^importer-change][^stepsecurity]

## Why it matters

Build pipelines that only download from Galaxy can work again. Pipelines that publish to
Galaxy, or that use an old token, still fail.[^ansible-forum]

The bigger question is whether any collection was changed. The Ansible team says that it
saw no evidence of this.[^ansible-forum] StepSecurity checked 1,026
collection versions published between 7 and 26 December and found no harmful change
that would reach users. It also says that this is **not an all-clear**, because public
copies do not show everything.[^stepsecurity]

The attacker's code also asked Galaxy's database for the GitHub login tokens of
Galaxy users.[^stepsecurity]

## What to do

These steps come from StepSecurity, except where noted.[^stepsecurity]

1. **List what you downloaded from Galaxy since 7 December**, including build
   pipelines and mirrors. Copies installed earlier and not downloaded again have a
   lower risk.
2. **Keep the evidence.** Do not delete or refresh caches and mirrors yet.
3. **Compare your copies** with the publisher's Git tag or GitHub release, not with a
   new download from Galaxy.
4. **If you ever logged in to Galaxy with GitHub**, remove the "Ansible Galaxy" app in
   your GitHub settings. Allow it again only when you need to log in.
5. **If you use a Galaxy API token**, create a new one. The old one does not work any
   more.[^ansible-forum]
6. **If you run your own `galaxy_ng` server** where users can upload collections, set
   `run_ansible_doc = False` in the importer configuration until there is a fix.

Check the forum post for the return of uploads and the result of the review.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^ansible-forum]: [Ansible Community Forum: Galaxy.ansible.com currently down](https://forum.ansible.com/t/galaxy-ansible-com-currently-down/47041)
[^importer-change]: [galaxy_ng commit: update importer configuration](https://github.com/ansible/galaxy_ng/commit/8dc9a6bbf5febf8fc697b0b33d579ae2dc91f655)
[^stepsecurity]: [StepSecurity: Ansible Galaxy compromise analysis](https://www.stepsecurity.io/blog/ansible-galaxy-compromise-what-we-verified-how-to-check-exposure)
