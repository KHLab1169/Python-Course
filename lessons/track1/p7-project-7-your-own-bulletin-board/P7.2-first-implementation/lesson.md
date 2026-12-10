# First implementation

Pages to list messages as threads, read one, and post a new one.

## Idea

The first implementation builds the three pages with Flask and SQLite. The main page loads all messages in one query, groups them into a tree as in the previous lesson, and passes it to a template. Templates can loop, and Jinja's `loop(...)` inside a `recursive` for-loop lets a template draw a tree of any depth.

The edit page is a form with subject, sender and text, plus a hidden `reply_to` field when you are answering a message. Its subject can start as "Re: " plus the original subject. When the form is posted, the save route inserts a row with `?` placeholders and redirects to the main page.

Two habits keep the board correct. Open a fresh database connection per request (or use Flask's `g` object to share one during a request), because connections should not be shared between the threads a web server uses. And commit after inserting, or the new message is never saved: the `with conn:` block does this automatically.

## How

- Load all rows once, build a tree, render it with a recursive template loop.
- Edit page: `?reply_to=ID` prefills the hidden field and "Re: subject".
- Save: `INSERT ... VALUES (?, ?, ?, ?)`, then `redirect(url_for("main"))`.
- `with conn:` commits on success and rolls back on error.
- Show each message with a link: `url_for("view", id=m["id"])`.

## Common mistakes

**Building SQL with f-strings.** Users could run their own SQL. Always use placeholders.

**Forgetting to commit.** Without `with conn:` or `conn.commit()`, new messages vanish.

**Storing an empty string for "no parent".** Convert it to `None` so `IS NULL` finds the thread starters.

## Key points

- Load all messages once and render the tree with a recursive template loop.
- A hidden `reply_to` field links a reply to its parent.
- Insert with placeholders, commit, then redirect.
- Use a fresh connection per request.
