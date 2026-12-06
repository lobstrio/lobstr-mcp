# lobstr.io

## What it covers

Structured records from websites, as JSON with the same fields every time: local businesses and their reviews, hotels and stays, homes for sale and other listings, products and their prices, news, posts and profiles on X, the contacts on a company's website, and more each week.

## Where to start

1. `find_operations` with what the user needs, in plain words: the operations that fit, with their price in credits.
2. `get_operation` on the one that fits: its options, the fields of its records, its errors.
3. `run_operation` with those options: one page of records. When `next` is not null, call `run_operation` again with `next` for the following page; stop when you have enough.
4. `get_balance` for the credits left. An empty page or a failed call costs nothing.
5. An operation that fails without a clear error, a missing field, an operation that does not exist yet: `send_feedback` tells lobstr.io's team, free.

Kiro signs the user in to lobstr.io when it connects (OAuth, in the browser): no API key to paste. The free plan has 100 credits a month.
