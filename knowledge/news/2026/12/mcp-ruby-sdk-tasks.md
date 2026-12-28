---
type: News Brief
title: MCP Ruby SDK 1.14 adds beta Tasks support
description: Ruby MCP clients and servers can opt into task-based tool calls and handle input during a task.
tags: [news, mcp, ruby, ai-tools]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
published: 2026-12-15
stale_after: 2027-03-15
sources:
  - id: ruby-sdk-114-release
    title: MCP Ruby SDK 1.14.0 release notes
    resource: https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.14.0
  - id: ruby-sdk-114-tasks
    title: MCP Ruby SDK 1.14.0 Tasks documentation
    resource: https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.14.0/docs/_extensions/tasks.md
---

# MCP Ruby SDK 1.14 adds beta Tasks support

## What changed

The MCP Ruby SDK added the beta Tasks extension in v1.14.0. With
task augmentation enabled, a tool call can return a task that the
client polls. A task awaiting input can report `input_required`, and
the client can answer with `tasks/update`.[^ruby-sdk-114-release][^ruby-sdk-114-tasks]

## What to check

In a test integration, use a harmless tool that requests input and
returns a fixed result. Verify that the client observes the pending
input, sends a response, and receives the completed result. Include
the existing synchronous call in upgrade tests so you cover both
client paths.[^ruby-sdk-114-tasks]

## Related links

- [December 2026](index.md)
- [News](../../index.md)
- [Knowledge home](../../../index.md)

[^ruby-sdk-114-release]: [MCP Ruby SDK 1.14.0 release notes](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.14.0)
[^ruby-sdk-114-tasks]: [MCP Ruby SDK 1.14.0 Tasks documentation](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.14.0/docs/_extensions/tasks.md)
