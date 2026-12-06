---
name: lobstr-io
description: "Get structured records from websites with the lobstr.io MCP tools: local businesses and their reviews, hotels and stays, homes for sale and other listings, products and their prices, news, posts and profiles on X, the contacts on a company's website, and more each week. Use it when the user needs current data from a website, even when they do not name lobstr.io."
---

# lobstr.io

lobstr.io returns what a website shows as structured records, as JSON with the same fields every time, one page per call at a fixed price in credits. Use the tools of the `lobstr-io_lobstr-io` MCP server: they carry the user's sign-in, so there is no API key to look for.

## Where to start

1. `find_operations` with what the user needs, in plain words: the operations that fit, with their price in credits.
2. `get_operation` on the one that fits: its options, the fields of its records, its errors.
3. `run_operation` with those options: one page of records. When `next` is not null, call `run_operation` again with `next` for the following page; stop when you have enough.
4. `get_balance` for the credits left. An empty page or a failed call costs nothing.
5. An operation that fails without a clear error, a missing field, an operation that does not exist yet: `send_feedback` tells lobstr.io's team, free.

## Sign-in

`find_operations` and `get_operation` work without an account. The other tools need the user's lobstr.io account: if a tool answers that sign-in is required, ask the user to open `/mcp`, select `lobstr-io_lobstr-io` and choose **Authenticate**, then call the tool again. The free plan has 100 credits a month.
