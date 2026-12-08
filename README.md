<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/logo-dark.svg">
    <img src=".github/assets/logo-light.svg" alt="lobstr.io" width="64">
  </picture>
</p>

<h1 align="center">lobstr.io MCP server</h1>

<p align="center">Web data API for your AI agents: one call, JSON back in seconds, the same fields every time. The whole lobstr.io API in five tools, for Claude, ChatGPT, Cursor and any MCP client.</p>

<p align="center">
  <a href="https://docs.lobstr.io/agents?utm_source=lobstr-mcp&utm_medium=readme"><strong>Docs</strong></a> ·
  <a href="https://api.lobstr.io/v2/catalog.md"><strong>Catalog</strong></a> ·
  <a href="https://app.lobstr.io/dashboard/api"><strong>API key</strong></a> ·
  <a href="https://www.lobstr.io/pricing?utm_source=lobstr-mcp&utm_medium=readme"><strong>Pricing</strong></a>
</p>

<p align="center">
  <a href="https://glama.ai/mcp/connectors/io.github.lobstrio/lobstr-mcp"><img src="https://glama.ai/mcp/connectors/io.github.lobstrio/lobstr-mcp/badges/score.svg" alt="lobstr.io MCP connector on Glama"></a>
</p>

---

The server is hosted: there is nothing to install. It lives at `https://api.lobstr.io/v2/mcp`: you sign in to lobstr.io when a tool needs your account, or send your API key, from the [app](https://app.lobstr.io/dashboard/api). The free plan has 100 credits a month.

## Connect

**Claude Code** (the plugin: you sign in to lobstr.io, no key to copy)

```text
/plugin install lobstr --marketplace lobstrio/lobstr-mcp
```

Or without the plugin:

```bash
claude mcp add --transport http lobstr https://api.lobstr.io/v2/mcp \
  --header "Authorization: Bearer YOUR_API_KEY"
```

**Gemini CLI** (the extension, the key asked once and kept secret)

```bash
gemini extensions install https://github.com/lobstrio/lobstr-mcp
```

**Cursor** (one click: you sign in to lobstr.io when a tool needs your account)

<a href="https://cursor.com/en/install-mcp?name=lobstr&config=eyJ1cmwiOiJodHRwczovL2FwaS5sb2JzdHIuaW8vdjIvbWNwIn0%3D"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/add-to-cursor-dark.png"><img src=".github/assets/add-to-cursor.png" alt="Add to Cursor" width="146"></picture></a>

**VS Code** (one click, the same sign-in)

<a href="https://vscode.dev/redirect/mcp/install?name=lobstr&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.lobstr.io%2Fv2%2Fmcp%22%7D"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/assets/add-to-vscode-dark.png"><img src=".github/assets/add-to-vscode.png" alt="Add to VS Code" width="155"></picture></a>

**Grok** (the plugin: you sign in to lobstr.io when Grok connects, no key to copy)

```bash
grok plugin install lobstrio/lobstr-mcp#grok-plugin --trust
```

Then `/mcps`, pick lobstr-io and press `i` to sign in.

**Hermes Agent** (one command, and Hermes opens lobstr.io's sign-in)

```bash
hermes mcp add lobstr-io --url "https://api.lobstr.io/v2/mcp?login=1" --auth oauth
```

**Kiro** (the power: Kiro signs you in to lobstr.io when it connects)

In the Powers panel, **Add Custom Power**, then **Import power from a repository URL**:

```text
https://github.com/lobstrio/lobstr-mcp/tree/main/powers/lobstr-io
```

**Antigravity** (the plugin: the five tools and a skill that uses them)

```bash
agy plugin install https://github.com/lobstrio/lobstr-mcp/tree/main/antigravity-plugin
```

Then `/mcp`, pick `lobstr-io_lobstr-io` and choose **Authenticate** to sign in.

**Windsurf and any client that reads `mcpServers`**

```json
{
  "mcpServers": {
    "lobstr": {
      "url": "https://api.lobstr.io/v2/mcp",
      "headers": { "Authorization": "Bearer YOUR_API_KEY" }
    }
  }
}
```

**Claude, ChatGPT and any client that takes a URL** (a custom connector): the URL alone, and you sign in to lobstr.io when it asks.

```text
https://api.lobstr.io/v2/mcp
```

A client that signs in only when it connects (Hermes, Grok, Kiro, Raycast): add `?login=1`, and lobstr.io asks for the sign-in at once.

Or paste this to your agent:

```text
Connect the lobstr.io MCP server (https://api.lobstr.io/v2/mcp)
with my API key. Then find the operation that fits,
tell me what it costs, and get every bakery in Austin
from Google Maps with its phone number.
```

## Five tools

| Tool | What it gives |
| --- | --- |
| `find_operations` | The operations that fit what you need, with their price. |
| `get_operation` | An operation's options, the fields of its records, its errors. |
| `run_operation` | One page of records, what it cost, and the call for the next page. |
| `get_balance` | The credits left, and what one credit costs on your plan. |
| `send_feedback` | What went wrong or what you need, to lobstr.io's team. Free. |

They go through the API itself: an agent gets the same answers, errors and prices as your code. Listing the tools needs no key.

## The skill

Agents that read skills get the whole API from lobstr.io's [skill](skills/lobstr-io/SKILL.md), with your API key. In Claude Code, Codex, Cursor and the other agents that read skills, from [skills.sh](https://skills.sh/lobstrio/lobstr-mcp/lobstr-io):

```bash
npx skills add lobstrio/lobstr-mcp
```

In OpenClaw, from ClawHub: `openclaw skills install @lobstrio/lobstr-io`.

## Dify

The [lobstr.io plugin](https://marketplace.dify.ai/plugin/lobstrio/lobstr-io) on the Dify Marketplace gives a Dify agent the five tools, and runs any operation as a step of a workflow. In Dify, open **Marketplace**, search for lobstr.io and install it, then authorize it with your API key. Guide: [docs.lobstr.io/dify](https://docs.lobstr.io/dify?utm_source=lobstr-mcp&utm_medium=readme). Code: [dify-plugin](dify-plugin).

## For agents that read

- [lobstr.io/llms.txt](https://www.lobstr.io/llms.txt): lobstr.io in one page, every operation with its price.
- [api.lobstr.io/v2/catalog.md](https://api.lobstr.io/v2/catalog.md): every operation; each one's whole contract at `/v2/catalog/{source}/{resource}/{verb}.md`.
- [api.lobstr.io/v2/openapi.json](https://api.lobstr.io/v2/openapi.json): the API, for a client generator.

## The v1 server

The server for the batches (v1), squids, tasks and runs at `mcp.lobstr.io`, lives on the [`v1`](https://github.com/lobstrio/lobstr-mcp/tree/v1) branch, its last state tagged [`v1-final`](https://github.com/lobstrio/lobstr-mcp/releases/tag/v1-final).

## License

[Apache 2.0](LICENSE)
