---
type: News Brief
title: Proxmox fixes flaws that let console users take over the host
description: Someone with console access to one guest could run commands as root on the Proxmox VE host; updated packages are available for version 9.
tags: [news, security, vulnerability, virtualization]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: proxmox-advisories
    resource: https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/page-7
    title: "Proxmox VE security advisories, 22 and 23 December 2026"
  - id: console-analysis
    resource: https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root
    title: "StepSecurity analysis of CVE-2026-157312"
---

# Proxmox fixes flaws that let console users take over the host

## What happened

Proxmox VE is a platform for running virtual machines and containers, popular in
home labs and with hosting companies. On 22 December 2026, Proxmox fixed five
flaws in `spiceterm` and `vncterm`, the programs behind its SPICE and VNC text
consoles. A logged-in user with access to such a console could run code as root,
the account with full control, on the host.[^proxmox-advisories]

On 23 December it fixed a separate flaw in QEMU, CVE-2026-137688. That one lets
code inside a virtual machine reach the host.[^proxmox-advisories]

## Why it matters

A host runs many guests. Whoever controls the host can control all of them.

The risk depends on who can log in. If you share the server with customers,
students, or other teams, it is high. If only trusted administrators can log in,
the console flaws are hard to use, unless someone steals an account. The default
xterm.js console for containers is not affected, but users can still ask for a SPICE console
through the API.[^console-analysis]

StepSecurity, a security company, found no reports of attacks as of 25 December. It
also found no fixed packages for Proxmox VE 8, which has been out of support since
August 2026.[^console-analysis]

## What to do

1. Update every Proxmox VE 9 node. You need at least these
   versions:[^proxmox-advisories]

   | Package | Fixed version |
   | --- | --- |
   | `spiceterm` | 3.4.3 |
   | `vncterm` | 1.9.3 |
   | `pve-qemu-kvm` | 11.1.3-5 |

2. Close consoles that were open during the update. Stop and start virtual
   machines, or move them to an updated node, so that they use the new
   QEMU.[^console-analysis]
3. If you still run Proxmox VE 8, plan the move to version 9. Until then, give
   console access only to people you trust with the whole host.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^proxmox-advisories]: [Proxmox VE security advisories, 22 and 23 December 2026](https://forum.proxmox.com/threads/proxmox-virtual-environment-security-advisories.149331/page-7)
[^console-analysis]: [StepSecurity analysis of CVE-2026-157312](https://www.stepsecurity.io/blog/proxmox-cve-2026-157312-spiceterm-console-root)
