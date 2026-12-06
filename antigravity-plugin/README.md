# lobstr.io for Antigravity

Web data API for your AI agents: one call, JSON back in seconds, the same fields every time.

The plugin connects Antigravity to lobstr.io's hosted MCP server, `https://api.lobstr.io/v2/mcp`, with a skill that tells the agent how to use it. Ask for the data you need in plain words: local businesses and their reviews, hotels and stays, homes for sale, products and their prices, news, posts and profiles on X. lobstr.io finds the operation that fits and returns structured records a page at a time.

## Install

```bash
agy plugin install https://github.com/lobstrio/lobstr-mcp/tree/main/antigravity-plugin
```

Then sign in to lobstr.io: open `/mcp`, select `lobstr-io_lobstr-io`, choose **Authenticate** and approve Antigravity in your browser (OAuth). No API key to paste. The free plan has 100 credits a month.

## Tools

- `find_operations`: the operations that fit what you need, with their price.
- `get_operation`: an operation's options, the fields of its records, its errors.
- `run_operation`: one page of records, what it cost, and the call for the next page.
- `get_balance`: the credits left, and what one credit costs on your plan.
- `send_feedback`: what went wrong or what you need, to lobstr.io's team.

Docs: https://docs.lobstr.io/agents · Support: https://help.lobstr.io or contact@lobstr.io · Privacy: https://www.lobstr.io/legal/privacy-notice · License: Apache-2.0
