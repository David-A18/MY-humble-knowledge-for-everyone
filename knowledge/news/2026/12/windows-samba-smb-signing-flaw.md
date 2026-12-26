---
type: News Brief
title: File-sharing flaw in Windows has no fix yet; Samba already has one
description: A weakness in SMB signing lets an attacker on the network path change shared files, and Windows administrators need a workaround until Microsoft releases an update.
tags: [news, security, vulnerability, windows, linux]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: microsoft-advisory
    resource: https://msrc.microsoft.com/update-guide/vulnerability/ADV260003
    title: "Microsoft advisory ADV260003: SMB AES-GMAC signing nonce reuse"
  - id: samba-advisory
    resource: https://www.samba.org/samba/security/CVE-2026-126983.html
    title: "Samba security announcement for CVE-2026-126983"
---

# File-sharing flaw in Windows has no fix yet; Samba already has one

## What happened

On 23 December 2026, Microsoft published an advisory about CVE-2026-126983, a flaw
in SMB 3.1.1. SMB is the protocol that Windows uses for shared folders. Microsoft
is working on an update but gives no date.[^microsoft-advisory]

The problem is in one method for signing SMB messages, called AES-GMAC. The design
of the protocol causes it, so other SMB products can have it too. Samba, which
provides SMB on Linux and other systems, has already released
fixes.[^samba-advisory]

| System | Affected | Fix |
| --- | --- | --- |
| Windows | Windows 11 23H2 to 26H2, Windows Server 2022 and 2025 | Not available yet; use a workaround[^microsoft-advisory] |
| Samba | All versions since 4.15.0 | 4.25.3, 4.24.10, or 4.23.14[^samba-advisory] |

## Why it matters

An attacker who can intercept the traffic can forge signed messages. They can then
read, change, or delete the files that the user can access, without an account on
the server.[^microsoft-advisory]

This is not easy to do, because the attacker must already be between the two
computers. When it published the advisory, Microsoft knew of no attacks and rated
them as less likely. The flaw is already public.[^microsoft-advisory]

## What to do

1. **Samba:** install a fixed version. If you cannot do it now, the Samba
   announcement has a two-line configuration workaround.[^samba-advisory]
2. **Windows:** choose a workaround from Microsoft's advisory and test it first.
   - **Require SMB encryption.** Clients older than SMB 3.0 can no longer connect.
   - **Remove AES-GMAC from the signing methods.** This needs a restart and makes
     signing slower.
   - **Turn off SMB Multichannel.** This can reduce performance a
     lot.[^microsoft-advisory]
3. **If you use SMB over RDMA** (fast storage networks): only require encryption.
   Microsoft warns that using another signing method can crash these
   systems.[^microsoft-advisory]
4. **Everyone:** allow SMB (TCP port 445) only on trusted networks. For a NAS or
   another device, ask the vendor whether it is affected.

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^microsoft-advisory]: [Microsoft advisory ADV260003: SMB AES-GMAC signing nonce reuse](https://msrc.microsoft.com/update-guide/vulnerability/ADV260003)
[^samba-advisory]: [Samba security announcement for CVE-2026-126983](https://www.samba.org/samba/security/CVE-2026-126983.html)
