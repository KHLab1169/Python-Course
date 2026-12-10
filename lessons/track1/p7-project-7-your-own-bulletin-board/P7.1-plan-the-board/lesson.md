# Plan the board

Design a messages table that supports replies, and plan the pages: list, view and post.

## Idea

The seventh project is a **bulletin board**: people post messages and reply to each other, and the replies form **threads**. The data lives in a database, and planning the table is the heart of the design. Each message gets an `id`, a `subject`, a `sender`, the `text` and the time it was posted. Threads come from one extra column, `reply_to`, which holds the id of the message being answered, or nothing (`NULL`) for a message that starts a new thread.

That single column turns a flat table into a **tree**: every message knows its parent, and the children of a message are the rows whose `reply_to` is its id. This is called an **adjacency list**, and it is the usual way to store trees in a relational database.

Then plan the pages: a **main page** listing all threads as an indented tree, a **view** page showing one message with a Reply link, and an **edit** page with a form for new messages and replies. SQLite, built into Python as `sqlite3`, is perfect for this: the whole database is one file.

## How

- Table: `id INTEGER PRIMARY KEY`, `subject`, `sender`, `text`, `posted`, `reply_to INTEGER` (NULL for new threads).
- Children of message `m`: `SELECT ... WHERE reply_to = ?` with `m`.
- Top-level messages: `WHERE reply_to IS NULL` (not `= NULL`).
- Three pages: main (tree), view (one message), edit (new post or reply).
- Always pass values with `?` placeholders.

## Common mistakes

**Writing `reply_to = NULL`.** It matches nothing. Use `IS NULL`.

**A separate table per thread.** One table with a parent column handles any depth.

**Querying the database once per message to find its replies.** Load the rows once and group them in Python.

## Key points

- A `reply_to` column pointing at the parent turns a table into threads.
- Thread starters have `reply_to` NULL; find them with `IS NULL`.
- Group rows by parent, then walk the tree recursively.
- Plan the pages: list, view and post.
