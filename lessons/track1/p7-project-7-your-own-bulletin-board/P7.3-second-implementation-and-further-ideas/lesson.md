# Second implementation and further ideas

Make it nicer and safer.

## Idea

The second implementation makes the board nicer and safer. **Escaping** comes first: if the board showed raw HTML from its users, anyone could post a script that runs in every visitor's browser (an attack called cross-site scripting). Jinja templates escape values automatically, and `markupsafe.escape` does it by hand. Never mark user text as safe.

**Validation** catches bad posts before they reach the database: an empty subject, a missing name, a message thousands of characters long, or a `reply_to` that points at a message that does not exist. Show the form again with a clear message instead of failing.

As the board grows, the main page needs **pagination**: show twenty threads per page with Next and Previous links. SQL does the work with `LIMIT` (how many rows) and `OFFSET` (how many to skip), so the database only returns one page. Other ideas: a search box with `LIKE`, newest threads first, and counting replies per thread with `COUNT` and `GROUP BY`.

## How

- Templates escape automatically; `markupsafe.escape(text)` escapes by hand.
- Validate each field and return the form with error messages when something is wrong.
- Pagination: `LIMIT ? OFFSET ?` with `(page - 1) * per_page` as the offset.
- Count pages with `math.ceil(total / per_page)`.
- Search: `WHERE subject LIKE ?` with `f"%{term}%"` as the value.

## Common mistakes

**Marking user text as safe to allow formatting.** That opens the door to scripts. Escape everything users write.

**Loading every row and slicing in Python.** Let SQL do it with `LIMIT` and `OFFSET`.

**Reporting one error at a time.** Collect them all and show them together.

## Key points

- Escape all user text; templates do this automatically.
- Validate posts and show the form again with clear messages.
- `LIMIT` and `OFFSET` return one page of rows.
- Search with `LIKE`, sort newest first, count replies with `GROUP BY`.
