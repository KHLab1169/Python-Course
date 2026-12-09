# SQL with sqlite3

Schemas, keys, indexes, joins, GROUP BY, transactions and parametrized queries.

## Idea

A relational database stores data in **tables** of rows and columns, with a **schema** saying what each column holds. Every table gets a **primary key** that identifies each row; a **foreign key** refers to a row in another table (an order's `customer_id`), and the database can enforce that it points somewhere real. SQLite, built into Python as `sqlite3`, is a full SQL database in a single file, ideal for learning, tests, tools and many small applications.

The core of SQL: `SELECT` columns `FROM` a table `WHERE` a condition, `ORDER BY`, `LIMIT`. A **JOIN** combines rows from related tables (orders with their customers). **GROUP BY** with aggregate functions (`COUNT`, `SUM`, `AVG`) summarises groups, and `HAVING` filters the groups. An **index** on columns you search or join by turns full-table scans into fast lookups; `EXPLAIN QUERY PLAN` shows whether one is used.

Two rules matter in Python. Always pass values as **parameters** (`?` placeholders), never with f-strings: placeholders prevent SQL injection and handle quoting. And group related changes into a **transaction**: `with con:` commits if the block succeeds and **rolls back** if it raises, so a transfer that debits one account can never forget to credit the other.

## How

- `con = sqlite3.connect("app.db")`; `con.row_factory = sqlite3.Row` for rows by name.
- `CREATE TABLE ... (id INTEGER PRIMARY KEY, ..., FOREIGN KEY (x) REFERENCES t(id))`; enable with `PRAGMA foreign_keys = ON`.
- `con.execute("... WHERE id = ?", (id,))`; `executemany` for bulk inserts.
- `JOIN ... ON`, `GROUP BY`, `HAVING`, `ORDER BY`, `LIMIT`.
- `CREATE INDEX idx_orders_customer ON orders(customer_id)`; check with `EXPLAIN QUERY PLAN`.
- `with con:` for transactions: commit on success, rollback on error.

## Common mistakes

**Building SQL with f-strings.** That is SQL injection. Use `?` placeholders.

**Multi-step changes outside a transaction.** A crash halfway leaves inconsistent data. Use `with con:`.

**Forgetting `PRAGMA foreign_keys = ON` in SQLite.** Foreign keys are not enforced without it.

## Key points

- Tables, primary keys and foreign keys model related data.
- SELECT with JOIN, GROUP BY and HAVING answers most questions.
- Indexes speed up searches and joins; check with EXPLAIN QUERY PLAN.
- Parameters prevent injection; transactions keep changes all-or-nothing.
