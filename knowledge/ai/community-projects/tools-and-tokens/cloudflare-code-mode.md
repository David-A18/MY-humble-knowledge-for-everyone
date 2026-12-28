---
type: "Explanation"
title: "Cloudflare Code Mode: large MCP servers for about 1,000 tokens"
description: "Code Mode lets a model write a short program against an API instead of loading every tool. How it works, what it saves, how to connect and build with it, and its risks."
tags: [ai, community-projects, mcp, tokens, cloudflare]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: first
    resource: https://blog.cloudflare.com/code-mode/
    title: "Code Mode: the better way to use MCP, Cloudflare, 26 September 2025"
  - id: second
    resource: https://blog.cloudflare.com/code-mode-mcp/
    title: "Code Mode: give agents an entire API in 1,000 tokens, Cloudflare, 20 February 2026"
  - id: repo
    resource: https://github.com/cloudflare/mcp
    title: "cloudflare/mcp repository and README"
  - id: docs
    resource: https://developers.cloudflare.com/agents/model-context-protocol/guides/build-codemode-mcp-server/
    title: "Code Mode for MCP servers, Cloudflare documentation"
  - id: anthropic
    resource: https://www.anthropic.com/research/code-execution-with-mcp
    title: "Code execution with MCP, Anthropic, 4 November 2025"
  - id: hn-pattern
    resource: https://news.ycombinator.com/item?id=47398199
    title: "Hacker News comment on the two-tool pattern"
  - id: hn-build
    resource: https://news.ycombinator.com/item?id=45405584
    title: "Hacker News discussion of a community Code Mode server"
---

# Cloudflare Code Mode: large MCP servers for about 1,000 tokens

Every MCP tool you connect puts its description into the model's context, even when it is never used. Code Mode replaces that long list with one or two tools that run code: the model writes a small program, the program calls the API, and only the answer comes back. Cloudflare reports that its whole API then costs about 1,000 tokens instead of 1.17 million.[^second]

Code Mode does not replace MCP. The server is still an MCP server, and MCP still handles the connection, permissions and documentation. What changes is how the tools are shown to the model.

## Who made it

| | |
| --- | --- |
| Idea and first article | Kenton Varda and Sunil Pai, Cloudflare[^first] |
| Server for the whole API | Matt Carey, Cloudflare[^second] |
| Code | [cloudflare/mcp](https://github.com/cloudflare/mcp), Apache-2.0 |
| Similar work | Adam Jones and Conor Kelly, Anthropic, on code execution with MCP[^anthropic] |

## The problem

Ordinary tool use spends tokens twice:

1. **Descriptions.** All tool definitions are loaded before you ask anything.
2. **Results in the middle.** If step two needs the result of step one, that result passes through the model, which copies it into the next call.

Cloudflare adds a second argument. Models have read huge amounts of real code, but have seen tool calls mostly in training examples made for the purpose. So they tend to be better at writing code than at choosing among many tools.[^first]

## A small example

Suppose you want the names of the rule sets on a website. The model writes this:

```js
async () => {
  const response = await cloudflare.request({
    method: "GET",
    path: `/zones/${zoneId}/rulesets`
  });
  return response.result.map((r) => r.name);
}
```

What it does: asks the API for every rule set, then returns only the names. The full reply never reaches the model.

Loops, filters and "if this, then that" steps can go in the same program, so several calls can cost one turn.

## How the Cloudflare server works

1. **`search`**: the model writes code that looks through the API description and returns only the parts it needs.
2. **`execute`**: the model writes code that makes the calls.

The current server also has `docs`, to search the documentation, and `whoami`.[^repo]

The code runs in a Worker isolate: a small, short-lived JavaScript sandbox. It has no file system and no environment variables, and outside requests are blocked unless allowed. It starts in milliseconds and is thrown away afterwards. The access keys stay outside, so the generated code never sees them.[^first][^second]

## What it saves

The repository compares ways of offering the same Cloudflare API:[^repo]

| Way of offering the API | Tokens before you ask anything |
| --- | ---: |
| Paste the whole API description | about 2,000,000 |
| One MCP tool per operation, full details | 1,170,523 |
| One MCP tool per operation, required fields only | 244,047 |
| Code Mode | about 1,100 |

Anthropic describes the same effect with a different example: about 150,000 tokens down to 2,000.[^anthropic]

These figures count what is loaded to describe the tools. They are not your whole bill, because writing the code and reading the results still cost tokens. An API with five tools has little to save.

## Connect to the Cloudflare server

Add this to your MCP client:

```json
{
  "mcpServers": {
    "cloudflare-api": { "url": "https://mcp.cloudflare.com/mcp" }
  }
}
```

What it does: connects your agent to the server. On first use Cloudflare asks you to sign in and choose which permissions to give.

- Give the fewest permissions that do the job. Start with read-only.
- For automation, you can use a Cloudflare API token instead of signing in.
- Add `?codemode=false` to the address to turn Code Mode off and get ordinary tools.
- Results are cut at about 6,000 tokens, so ask for the fields you need.[^repo]

## Use it in your own server

Cloudflare publishes the parts as `@cloudflare/codemode`:[^docs]

| You have | Use | The model sees |
| --- | --- | --- |
| An MCP server already | `codeMcpServer()` | One `code` tool that can call all your tools |
| An OpenAPI description | `openApiMcpServer()` | `search` and `execute` |

```bash
npm install @cloudflare/codemode agents @modelcontextprotocol/sdk zod
```

What it does: installs the Code Mode package and the MCP packages it works with. You also need a Worker with a Worker Loader binding, which is what starts the sandboxes.

## Four ways to cut tool tokens

Cloudflare's second article compares them fairly:[^second]

| Way | Good at | Costs |
| --- | --- | --- |
| Code Mode in the client | Combining many servers | The agent must ship a safe sandbox |
| Code Mode in the server | A fixed, small cost with no change to the agent | Covers one server at a time |
| Command-line tools | Agents learn them from `--help` | The agent needs a shell, which is a wider risk |
| Tool search | Loads only tools that look relevant | Search must be good, and each match still costs tokens |

## Risks to plan for

- **One approval can cover many actions.** The documentation warns that Code Mode gives no lasting approval for each call inside a program. Check permissions in the code that does the work, before anything changes.[^docs]
- **It is marked experimental**, and may change in ways that break your code.[^docs]
- **A sandbox is real work.** Anthropic's article says the savings should be weighed against running, limiting and watching that sandbox.[^anthropic]
- **Keep secrets out of results.** Anything a call returns can be read by the generated code.

## What people say

- A Hacker News reader who had used the pattern praised the small `search` and `execute` pair.[^hn-pattern]
- Others built their own versions, such as [jx-codes/codemode-mcp](https://github.com/jx-codes/codemode-mcp), whose launch thread drew a long discussion.[^hn-build]

## When to use something else

Keep ordinary tools when you have only a few, when each action needs its own approval, or when you cannot run a safe sandbox.

## Evidence and limits

This page was written from the two Cloudflare articles, the documentation, the repository and Anthropic's article, read on 25 December 2026. The token counts are Cloudflare's and Anthropic's own. Nothing was run here. No independent test of the savings was found.

## Related links

- [Model Context Protocol](../../ai-tooling/model-context-protocol.md)
- [CLI-Anything](cli-anything.md)
- [Who made these projects](../who-made-these-projects.md)
- [Back to tools and tokens](index.md)
- [Back to root index](../../../../README.md)

[^first]: [Code Mode: the better way to use MCP, Cloudflare, 26 September 2025](https://blog.cloudflare.com/code-mode/)
[^second]: [Code Mode: give agents an entire API in 1,000 tokens, Cloudflare, 20 February 2026](https://blog.cloudflare.com/code-mode-mcp/)
[^repo]: [cloudflare/mcp repository and README](https://github.com/cloudflare/mcp)
[^docs]: [Code Mode for MCP servers, Cloudflare documentation](https://developers.cloudflare.com/agents/model-context-protocol/guides/build-codemode-mcp-server/)
[^anthropic]: [Code execution with MCP, Anthropic, 4 November 2025](https://www.anthropic.com/research/code-execution-with-mcp)
[^hn-pattern]: [Hacker News comment on the two-tool pattern](https://news.ycombinator.com/item?id=47398199)
[^hn-build]: [Hacker News discussion of a community Code Mode server](https://news.ycombinator.com/item?id=45405584)
