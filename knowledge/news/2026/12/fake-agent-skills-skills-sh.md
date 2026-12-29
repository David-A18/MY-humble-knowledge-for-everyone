---
type: News Brief
title: Thousands of fake AI agent skills on skills.sh carried Windows malware
description: Attackers copied popular agent skills and pushed them to the top of the skills.sh lists, so anyone who installed skills in December should check the source.
tags: [news, ai, ai-tools, agent-skills, security, supply-chain]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-26
stale_after: 2027-03-26
sources:
  - id: vercel-bulletin
    resource: https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh
    title: "Vercel security bulletin: malicious agent skills listed on skills.sh"
  - id: jfrog-analysis
    resource: https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/
    title: "JFrog analysis of the skills.sh campaign"
---

# Thousands of fake AI agent skills on skills.sh carried Windows malware

## What happened

skills.sh is Vercel's directory of skills: instructions that you add to an AI
coding agent. On 21 December 2026, Vercel and the security company JFrog reported
that malicious skills had reached its Hot and Trending lists. They used the same
names as popular, real skills.[^vercel-bulletin][^jfrog-analysis]

JFrog counts about 10,000 of these skills. They came from free `surge.sh` websites
and from new GitHub repositories with names ending in `-kit`. It confirmed the
hidden malware in 4,628 of the GitHub skills and in a small sample of the others;
the rest match the same pattern. On 24 December it said the campaign seemed to be over for now.[^jfrog-analysis]

## Why it matters

The skill tells the agent to run a script. On Windows, the script can steal
browser passwords, session cookies, and wallet data.[^vercel-bulletin] A later
version installed a backdoor instead.[^jfrog-analysis]

- **Linux with a Windows drive, including WSL, is also at risk.**[^vercel-bulletin]
- **macOS and other Linux systems:** JFrog found no password theft. However, some
  versions from 21 December onward send details such as the computer name and
  username to the attacker.[^jfrog-analysis]
- **A high rank or a "Safe" audit result was not proof of safety.** Some malicious
  skills passed all three scanners shown on the site. One group of skills was clean
  when published and became malicious about two hours later.[^jfrog-analysis]

Vercel removed the `surge.sh` skills from its lists and search, and now shows a
warning on skills that were not scanned. This does not remove a skill from your
computer.[^vercel-bulletin]

## What to do

1. Look in your shell history for the skills you installed. Compare the full
   website or the GitHub owner and repository with the list in JFrog's report. The
   skill name alone, or a name ending in `-kit`, does not prove
   anything.[^vercel-bulletin]
2. **If you find a match:** stop using the skill and remove it from your agent's
   skill folders. Installing it does not always mean that the script
   ran.[^vercel-bulletin]
3. **If the match is on Windows, or on Linux with a Windows drive:** treat the
   computer as compromised. Disconnect it. From a clean device, change saved
   passwords, end active sessions, and replace API keys and
   tokens.[^vercel-bulletin] If the script ran, JFrog advises two more
   steps.[^jfrog-analysis] If you are not sure, assume that it ran.
   - **Reinstall Windows.** Cleaning the computer by hand is not reliable.
   - **If you had a crypto wallet extension in the browser:** create a new wallet
     with a new recovery phrase on a clean device, and move your funds to it.
4. **For later:** install skills only from owners you know, and read `SKILL.md` and
   its scripts first. Be careful with any skill that asks the agent to run a script
   right after installation.

## Related links

- [Vercel Skills promotes install and sync commands](vercel-skills-install-and-sync.md)
- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^vercel-bulletin]: [Vercel security bulletin: malicious agent skills listed on skills.sh](https://vercel.com/kb/bulletin/security-bulletin-malicious-agent-skills-listed-on-skills-sh)
[^jfrog-analysis]: [JFrog analysis of the skills.sh campaign](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/)
