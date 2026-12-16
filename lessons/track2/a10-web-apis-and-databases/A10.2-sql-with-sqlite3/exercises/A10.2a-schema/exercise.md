# Schema

Design tables for a bookshop (authors, books, orders) with keys and indexes.

Write the SQL for SQLite in a string called `SCHEMA` in schema.py.

## Hints

- List the nouns (author, book, order) and the relationships. A book has one author; an order has many books and a book is in many orders, so that many-to-many needs a fourth table.
- Store money as integer cents, copy the unit price into the order line (prices change later), and use CHECK constraints for rules like quantity > 0.
- Index foreign key columns and the columns you search or filter on. SQLite only enforces REFERENCES when you run PRAGMA foreign_keys = ON on each connection.

## Explanation

order_items is the join table that turns the many-to-many between orders and books into two one-to-many links, and its composite primary key stops the same book appearing twice in one order. Copying unit_price_cents means an old order still totals correctly after a price change. Integer cents avoid float rounding errors like 0.1 + 0.2 != 0.3. A common mistake is forgetting that SQLite ignores foreign keys unless the pragma is on.

## Checklist

- Design tables for a bookshop (authors, books, orders) with keys and indexes
