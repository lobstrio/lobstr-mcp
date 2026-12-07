# lobstr.io

Web data API for your AI agents: one call returns structured records from a website as JSON, the same fields every time, at a fixed price a call.

Ask for the data you need in plain words: local businesses and their reviews, hotels and stays, homes for sale and other listings, products and their prices, news, posts and profiles on X. The plugin finds the operation that fits, reads its options and runs it, a page at a time.

## Setup

1. Get your lobstr.io API key: https://app.lobstr.io/dashboard/api. The free plan has 100 credits a month, no card.
2. In Dify, install the lobstr.io plugin, then authorize it: paste your key in **lobstr.io API key** and save. Dify checks the key by reading your balance, which is free.

## Connection

The plugin connects to lobstr.io's API, `https://api.lobstr.io`, over HTTPS, with your key; there is no host or endpoint to set.

## Tools

| Tool | What it does | Cost |
| --- | --- | --- |
| Find operations | The operations that return the data you need, from words, with their price | Free |
| Get an operation | One operation's options, the fields of its records, its price and pagination | Free |
| Run an operation | One page of records as JSON, with `count`, `cost`, `balance` and `next` | The operation's credits |
| Get the balance | The credits your account can spend now, and its plan | Free |
| Send feedback | A problem or a need, to lobstr.io's team | Free |

An empty page and a failed call are free.

## In an agent

Add the lobstr.io tools to an Agent app, or to an Agent node in a workflow, and ask:

> The 5 best-rated bakeries in Austin, TX, with their phone number.

The agent finds `google_maps/places/search`, runs it with the fields it needs (`name,rating,phone`) and answers. For more records, it calls Run an operation again with the answer's `next`.

## In a workflow

Add a **Run an operation** node:

- Operation: `google_maps/places/search`
- Options: `{"query": "bakeries in Austin, TX"}`
- Fields: `name,rating,phone,address.full` (empty: every field)
- Limit: `20`

Its `json` output holds `results`, `count`, `cost`, `balance` and `next`. An error (a wrong option, no credits left) fails the node with lobstr.io's message and a link to its doc.

## Links

- Operations and their prices: https://api.lobstr.io/v2/catalog.md
- Docs: https://docs.lobstr.io/agents
- Pricing: https://www.lobstr.io/pricing
- Privacy: [PRIVACY.md](PRIVACY.md)
- Source: https://github.com/lobstrio/lobstr-mcp/tree/main/dify-plugin
- Support: https://help.lobstr.io or contact@lobstr.io
