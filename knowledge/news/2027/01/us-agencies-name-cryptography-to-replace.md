---
type: News Brief
title: US agencies name the cryptography to replace first, including P-256 and Ed25519
description: A statement from 30 December lists the algorithms to move away from, and NIST has brought its dates forward, with the first large change at the end of 2027.
tags: [news, security, cryptography]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2027-01-02
stale_after: 2027-07-02
sources:
  - id: joint-statement
    resource: https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography
    title: "USG Follow-Up Joint Statement on Post Quantum Cryptography, 30 December 2026"
  - id: nist-news
    resource: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
    title: "NIST: Accelerating Cryptographic Algorithm Transition Timelines"
  - id: nist-timelines
    resource: https://csrc.nist.gov/projects/crypto-transitions/timelines
    title: "NIST: Transition Timelines"
---

# US agencies name the cryptography to replace first, including P-256 and Ed25519

## What happened

In early December, US agencies said that AI labs had found weaknesses in some of the
cryptography used on the internet, but they did not name it. On 30 December 2026, five US
bodies, including CISA, the NSA, and NIST, published the list.[^joint-statement]

On the same day, NIST, which sets US cryptography standards, brought forward the dates
for leaving older algorithms.[^nist-news]

## Why it matters

Many systems use the algorithms on the list. P-256 and Ed25519 are common in website
certificates, SSH keys, and software signing.

| Algorithm | Advice from the agencies |
| --- | --- |
| DSA, old Diffie-Hellman groups (such as IKE groups 22, 23, and 24), and pairing-based cryptography | The most vulnerable. Act immediately.[^joint-statement] |
| Elliptic curves such as P-256 and Ed25519 | Move away quickly.[^joint-statement] |

NIST's new dates are:[^nist-timelines]

| When | What changes |
| --- | --- |
| Now | Elliptic curves smaller than 384 bits, including P-256 and Ed25519, are deprecated. They can still be used, but with some risk. |
| After 31 December 2027 | Those curves are no longer allowed for new signatures and keys. |
| After 31 December 2028 | RSA and the larger curves, such as P-384, become deprecated. |
| After 31 December 2032 | NIST plans to stop allowing all of these older public-key algorithms in general. |

"Not allowed" here means not approved by NIST. These algorithms will not stop working on
that day. The statement gives advice to private companies, and it does not say that
attackers are using the weaknesses today. NIST says that it is still confident in its
post-quantum standards: ML-KEM, ML-DSA, and SLH-DSA.[^nist-news]

## What to do

1. **Look for the most vulnerable group first**: DSA keys, VPN settings that use IKE
   groups 22 to 24, and products that use pairing-based cryptography. Turn them off or
   update them.
2. **List where you use P-256 and Ed25519**, and ask your suppliers when they will
   support the post-quantum standards.
3. **Choose the order.** The agencies say to start with important systems, data that must
   stay secret for a long time, keys that other systems trust, and systems on the
   internet.[^joint-statement]
4. **If post-quantum is not ready in your product**, use an algorithm that NIST still
   accepts as a step in between. Today that includes P-384, and RSA with 2048 bits or
   more.[^nist-timelines]
5. **Do not write your own cryptography.** Use supported updates of your libraries and
   services, and test before you change keys.

If you are learning, no action is needed. Keep the software on your devices up to date.

## Related links

- [The first brief on this subject, from December](../../2026/12/ai-labs-post-quantum-cryptography.md)
- [January 2027](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^joint-statement]: [USG Follow-Up Joint Statement on Post Quantum Cryptography, 30 December 2026](https://www.cisa.gov/news-events/news/usg-follow-joint-statement-post-quantum-cryptography)
[^nist-news]: [NIST: Accelerating Cryptographic Algorithm Transition Timelines](https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition)
[^nist-timelines]: [NIST: Transition Timelines](https://csrc.nist.gov/projects/crypto-transitions/timelines)
