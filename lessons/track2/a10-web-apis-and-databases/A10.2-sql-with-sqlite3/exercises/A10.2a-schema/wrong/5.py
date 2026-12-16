# --- schema.py ---
import sqlite3

SCHEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE authors (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    country TEXT
);

CREATE TABLE books (
    id          INTEGER PRIMARY KEY,
    author_id   INTEGER NOT NULL REFERENCES writers(id) ON DELETE RESTRICT,
    title       TEXT NOT NULL,
    isbn        TEXT NOT NULL UNIQUE,
    price_cents INTEGER NOT NULL CHECK (price_cents >= 0),
    published   INTEGER              -- year
);

CREATE TABLE orders (
    id         INTEGER PRIMARY KEY,
    customer   TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

-- one row per book in an order; the price is copied at order time
CREATE TABLE order_items (
    order_id         INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
    book_id          INTEGER NOT NULL REFERENCES books(id),
    quantity         INTEGER NOT NULL CHECK (quantity > 0),
    unit_price_cents INTEGER NOT NULL CHECK (unit_price_cents >= 0),
    PRIMARY KEY (order_id, book_id)
);

-- index the columns you join and filter on
CREATE INDEX idx_books_author     ON books(author_id);
CREATE INDEX idx_books_title      ON books(title);
CREATE INDEX idx_items_book       ON order_items(book_id);
CREATE INDEX idx_orders_customer  ON orders(customer);
"""

if __name__ == "__main__":
    con = sqlite3.connect(":memory:")
    con.executescript(SCHEMA)
    for (name,) in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name"):
        print(name)
