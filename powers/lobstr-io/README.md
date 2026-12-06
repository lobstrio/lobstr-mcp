# lobstr.io for Kiro

Web data API for your AI agents: one call, JSON back in seconds, the same fields every time.

The power connects Kiro to lobstr.io's hosted MCP server, `https://api.lobstr.io/v2/mcp`. Ask for the data you need in plain words: local businesses and their reviews, hotels and stays, homes for sale, products and their prices, news, posts and profiles on X. lobstr.io finds the operation that fits and returns structured records a page at a time.

## Install

In Kiro, open the Powers panel, then **Add Custom Power** → **Import power from a repository URL**, and paste:

```text
https://github.com/lobstrio/lobstr-mcp/tree/main/powers/lobstr-io
```

Kiro signs you in to lobstr.io when it connects (OAuth, in your browser). No API key to paste. The free plan has 100 credits a month.

## Tools

- `find_operations`: the operations that fit what you need, with their price.
- `get_operation`: an operation's options, the fields of its records, its errors.
- `run_operation`: one page of records, what it cost, and the call for the next page.
- `get_balance`: the credits left, and what one credit costs on your plan.
- `send_feedback`: what went wrong or what you need, to lobstr.io's team.

Docs: https://docs.lobstr.io/agents · Support: https://help.lobstr.io or contact@lobstr.io · Privacy: https://www.lobstr.io/legal/privacy-notice · License: Apache-2.0
