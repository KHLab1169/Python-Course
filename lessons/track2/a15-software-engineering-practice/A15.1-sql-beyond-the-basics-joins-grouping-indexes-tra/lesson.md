# SQL beyond the basics: joins, grouping, indexes, transactions

Combine tables with JOIN, summarise with GROUP BY, make queries fast with indexes, and keep data consistent with transactions, using sqlite3 and skills that carry over to PostgreSQL.

## Idea

Real applications keep their data in a relational database, and most of the value of SQL comes from four ideas beyond single-table SELECT. A **JOIN** combines rows from two tables that share a key: `orders JOIN customers ON orders.customer_id = customers.id`. An inner JOIN keeps only matching pairs; a **LEFT JOIN** keeps every row from the left table and fills the gaps with NULL, which is what you need for "all customers, including those with no orders". **GROUP BY** collapses rows into one per group so that `COUNT`, `SUM` and `AVG` can summarise them; `WHERE` filters rows before grouping and `HAVING` filters the groups afterwards.

An **index** is a sorted lookup structure on one or more columns. Without one, the database scans every row; with one, it jumps to the matches, turning O(n) into O(log n). Indexes speed up reads and slow down writes a little, so you add them for the columns you filter, join and sort on. `EXPLAIN QUERY PLAN` (EXPLAIN in PostgreSQL) shows whether a query uses one.

A **transaction** groups several statements so they succeed or fail together. This is the A (atomic) in ACID, and it is what stops a transfer from taking money out of one account without putting it into the other. In Python's sqlite3, `with conn:` commits at the end of the block and rolls back if an exception escapes. Always pass values as **parameters** (`?`), never by building the SQL string, which is how SQL injection happens. The same SQL works in PostgreSQL and MySQL with small differences, and ORMs such as SQLAlchemy and Django's generate it for you, so understanding it is what lets you debug them.

## How

- `FROM a JOIN b ON b.a_id = a.id` for matches only; `LEFT JOIN` to keep unmatched rows from a.
- `GROUP BY` one row per group; `WHERE` before grouping, `HAVING` after; `COALESCE(x, 0)` for NULL.
- `CREATE INDEX idx ON table(column)` for columns you filter or join on; check with EXPLAIN QUERY PLAN.
- `with conn:` wraps statements in a transaction: commit on success, rollback on error.
- Values go in as parameters: `conn.execute("... WHERE id = ?", (id,))`.

## Common mistakes

**INNER JOIN when you meant LEFT JOIN.** Rows without a match disappear from the report.

**Building SQL with f-strings.** That is SQL injection; use parameters.

**Several related writes without a transaction.** A crash in the middle leaves the data half-changed.

**No index on a column you filter by.** The query works in testing and crawls in production.

## Key points

- JOIN combines tables; LEFT JOIN keeps unmatched rows.
- GROUP BY summarises; WHERE filters rows, HAVING filters groups.
- Indexes make lookups fast; EXPLAIN shows whether they are used.
- Transactions make several writes all-or-nothing.
