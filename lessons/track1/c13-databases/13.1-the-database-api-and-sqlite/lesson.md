# The database API and SQLite

Connections, cursors, execute, commit, fetching results, and why you must use placeholders instead of building SQL strings.

## Idea

A **database** stores data in **tables** (rows and columns) and answers questions about it with **SQL**, a language made for that job. Python's `sqlite3` module talks to **SQLite**, a complete database stored in a single file (or in memory), with nothing to install. It is used in phones, browsers and countless programs, and it is perfect for learning and for small applications.

Every Python database module follows the same pattern, the **DB-API**. `sqlite3.connect("file.db")` opens a **connection**. You run SQL with `conn.execute(...)` (or through a **cursor**). Changes (INSERT, UPDATE, DELETE) are kept in a pending **transaction** until you call `conn.commit()`; queries (SELECT) give rows back, which you read with `fetchone()`, `fetchall()` or a `for` loop.

The most important rule: never build SQL by pasting values into a string. Use **placeholders** (`?`) and pass the values separately: `conn.execute("SELECT * FROM pets WHERE name = ?", (name,))`. The database then treats the value strictly as data. Building the string yourself allows **SQL injection**, where text typed by a user becomes part of the command, and also breaks on ordinary input like a name containing an apostrophe.

## How

- `conn = sqlite3.connect("data.db")` (or `":memory:"` for a throwaway database).
- `conn.execute("CREATE TABLE ...")`, `conn.execute("INSERT INTO t VALUES (?, ?)", (a, b))`, `conn.executemany(sql, rows)`.
- `conn.commit()` saves changes; `with conn:` commits automatically at the end of the block (or rolls back on error).
- `cur = conn.execute("SELECT ...")`; then `cur.fetchone()`, `cur.fetchall()` or `for row in cur:`.
- Placeholders `?` for values, always. Column and table names cannot be placeholders.
- `conn.row_factory = sqlite3.Row` lets you read columns by name: `row["name"]`.

## Common mistakes

**Building SQL with f-strings or `+`.** It invites injection and breaks on quotes. Always use `?` placeholders.

**Forgetting to commit.** Inserts look fine in your program but vanish when it ends. Call `conn.commit()` or use `with conn:`.

**Passing a single value without a tuple.** `execute(sql, ("ada"))` is a string, not a tuple. Write `("ada",)` with a comma.

**Using placeholders for table or column names.** They only work for values. Choose names from a fixed list in your code.

## Key points

- `sqlite3` gives you a full SQL database in a file, with no setup.
- Connect, execute SQL, commit changes, fetch query results.
- Always pass values through `?` placeholders, never by building the SQL string.
- `with conn:` commits on success and rolls back on error.
