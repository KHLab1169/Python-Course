# Top customers and a safe transfer

Two functions over an open sqlite3 connection.

Tables: customers(id, name), orders(id, customer_id, total_cents), accounts(id, balance).

top_customers(conn, n) returns the n biggest spenders as rows of (name, order_count, total_cents):
- Biggest total first; equal totals are ordered by name.
- Customers with no orders are included, with 0 orders and a total of 0 (LEFT JOIN, and COALESCE for the sum).
- Pass n as a query parameter.

transfer(conn, src, dst, cents) moves money between two accounts in one transaction:
- cents of 0 or less raises ValueError.
- An account id that does not exist (either one) raises LookupError.
- A balance smaller than cents raises ValueError.
- On success both updates are committed together; on any error nothing changes.

Use ? placeholders for every value; never build SQL with f-strings or format.

Example: with Ada's orders 500 and 700, Grace's 2000, top_customers(conn, 2) is [("Grace", 1, 2000), ("Ada", 2, 1200)].

## Hints

- Start from customers and LEFT JOIN orders ON orders.customer_id = customers.id, then GROUP BY the customer id.
- COUNT(o.id) counts only real orders (NULLs are skipped), and COALESCE(SUM(o.total_cents), 0) turns a missing total into 0. ORDER BY the total DESC, then the name, and LIMIT ?.
- For transfer, do the checks and both UPDATE statements inside 'with conn:': it commits if the block finishes and rolls back if anything raises.

## Explanation

The LEFT JOIN keeps customers without orders, which an inner JOIN silently drops; that is one of the most common reporting bugs. A transaction makes the two updates atomic: either both happen or neither does, so money can never leave one account without arriving in the other, even if the program crashes in between. Checking everything before the first UPDATE, inside the same transaction, keeps a refused transfer from leaving partial changes. Parameters (?) keep data out of the SQL text, which prevents SQL injection.
