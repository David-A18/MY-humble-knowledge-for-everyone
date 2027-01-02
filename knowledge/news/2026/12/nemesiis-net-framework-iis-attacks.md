---
type: News Brief
title: NemesIIS attacks hit Windows web servers; some Hyper-V systems were not offered the fix
description: Attackers use a critical .NET Framework flaw against IIS web servers, and Microsoft corrected a problem on 23 December that kept the update from Hyper-V systems.
tags: [news, security, vulnerability, windows, dotnet]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-27
stale_after: 2027-03-27
sources:
  - id: microsoft-advisory
    resource: https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748
    title: "Microsoft advisory for CVE-2026-142748"
  - id: cisa-alert
    resource: https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching
    title: "CISA alert on ASP.NET and .NET Framework vulnerabilities"
---

# NemesIIS attacks hit Windows web servers; some Hyper-V systems were not offered the fix

## What happened

On 8 December 2026, Microsoft fixed CVE-2026-142748, a critical flaw in .NET
Framework known as NemesIIS. An attacker without an account can run code on a
Windows web server (IIS) by sending it a specially made web request. One day later, Microsoft confirmed that attacks were happening.[^microsoft-advisory][^cisa-alert]

There is new information. On 23 December, Microsoft said that the December updates
were **not being offered to Hyper-V systems**. It has corrected this. Systems that
already have the December updates need nothing more.[^microsoft-advisory]

## Why it matters

A server that was not offered the update may look up to date when it is not.

The flaw is in ASP.NET itself, not in one website. Servers with only the default
applications are affected, and so are other products that use the same part of
ASP.NET.[^microsoft-advisory][^cisa-alert] .NET Core and .NET 5 or later are not
affected.[^microsoft-advisory]

A second IIS flaw, CVE-2026-105519, got its own update on 10 December. CISA, the US
cybersecurity agency, lists it as exploited too.[^cisa-alert]

## What to do

1. Check that both updates are really installed: .NET Framework from 8 December, and
   Windows from 10 December. Start with servers that can be reached from the
   internet, and check Hyper-V systems again.
2. Restart the whole system after the update. Then check the installed versions
   again.[^cisa-alert]
3. On servers that were exposed, change the ASP.NET machine keys after the update,
   and restart IIS.[^cisa-alert]
4. Look for signs of an attack in the logs, such as encoded quotation marks or line
   separators in web addresses. An update does not remove an attacker who is already
   inside.[^cisa-alert]
5. If you cannot update yet, limit access to the server. Firewall rules for web
   traffic help for a short time, but they do not replace the
   update.[^cisa-alert]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^microsoft-advisory]: [Microsoft advisory for CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)
[^cisa-alert]: [CISA alert on ASP.NET and .NET Framework vulnerabilities](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerabilities-impacting-aspnet-and-net-framework-require-immediate-patching)
