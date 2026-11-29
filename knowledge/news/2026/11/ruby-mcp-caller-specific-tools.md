---
type: News Brief
title: Ruby MCP SDK 1.12.0 adds caller-specific tool lists
description: Ruby MCP servers can choose which tools to list for each request, and resource registrations now require the fields defined by the protocol.
tags: [news, ai, ai-tools, mcp, open-source, ruby]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-11-29
stale_after: 2027-02-28
sources:
  - id: ruby-release
    resource: https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.12.0
    title: Ruby MCP SDK 1.12.0 release notes
  - id: ruby-change
    resource: https://github.com/modelcontextprotocol/ruby-sdk/pull/690
    title: Upstream implementation of caller-specific tool lists
---

# Ruby MCP SDK 1.12.0 adds caller-specific tool lists

## What happened

On 28 November 2026, the Ruby Model Context Protocol (MCP) SDK released
version 1.12.0. Its new `tools_list_handler` can select which tools to list
for each request. The release also raises `ArgumentError` when a resource
or resource template is registered without a required field.[^ruby-release]

## Why it matters

A shared server can tailor tool discovery to the caller. Treat discovery and
execution as separate checks. Verify that each tool call still enforces the
server's permissions, even if the caller knows the name of a tool omitted
from their list.[^ruby-change]

## What to do

Before upgrading, test tool listing and invocation with two callers who
have different permissions. Run your resource and resource-template
registration tests to catch missing fields that earlier versions
accepted.[^ruby-release][^ruby-change]

## Related links

- [November 2026](index.md)
- [News](../../index.md)
- [Ruby MCP SDK adds support for Agent Skills](ruby-mcp-sdk-agent-skills.md)
- [Knowledge home](../../../index.md)

[^ruby-release]: [Ruby MCP SDK 1.12.0 release notes](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.12.0)
[^ruby-change]: [Upstream implementation of caller-specific tool lists](https://github.com/modelcontextprotocol/ruby-sdk/pull/690)
