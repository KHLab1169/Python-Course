"""Bookshop queries.  Run: python bookshop.py"""
import sqlite3

SCHEMA = """PRAGMA foreign_keys = ON;

CREATE TABLE authors (
    id      INTEGER PRIMARY KEY,
    name    TEXT NOT NULL,
    country TEXT
);

CREATE TABLE books (
    id          INTEGER PRIMARY KEY,
    author_id   INTEGER NOT NULL REFERENCES authors(id) ON DELETE RESTRICT,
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
CREATE INDEX idx_orders_customer  ON orders(customer);"""

con = sqlite3.connect(":memory:")
con.row_factory = sqlite3.Row
con.executescript(SCHEMA)
con.executemany("INSERT INTO authors (id, name, country) VALUES (?, ?, ?)", [
    (1, "Ursula K. Le Guin", "US"), (2, "Gabrielle Roy", "CA"), (3, "Michel Tremblay", "CA"),
])
con.executemany(
    "INSERT INTO books (id, author_id, title, isbn, price_cents, published) VALUES (?, ?, ?, ?, ?, ?)", [
        (1, 1, "The Dispossessed", "978-0061054884", 1899, 1974),
        (2, 1, "A Wizard of Earthsea", "978-0547773742", 1499, 1968),
        (3, 2, "Bonheur d'occasion", "978-2890523319", 1695, 1945),
        (4, 3, "Les Belles-soeurs", "978-2760902321", 1295, 1968),
        (5, 2, "La Petite Poule d'Eau", "978-2890521674", 1495, 1950),
    ])
con.executemany("INSERT INTO orders (id, customer) VALUES (?, ?)", [(1, "kim"), (2, "lee"), (3, "kim")])
con.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?)", [
    (1, 1, 2, 1899), (1, 3, 1, 1695), (2, 2, 1, 1499), (2, 4, 3, 1295), (3, 1, 1, 1799),
])
con.commit()

print("-- every book with its author (JOIN)")
for r in con.execute("""
        SELECT b.title, a.name AS author, b.published
        FROM books b JOIN authors a ON a.id = b.author_id
        ORDER BY b.published"""):
    print(f"{r['published']}  {r['title']:<22} {r['author']}")

print("-- authors with more than $30 in sales (GROUP BY + HAVING)")
for r in con.execute("""
        SELECT a.name, SUM(oi.quantity) AS copies,
               SUM(oi.quantity * oi.unit_price_cents) AS revenue_cents
        FROM authors a
        JOIN books b        ON b.author_id = a.id
        JOIN order_items oi ON oi.book_id = b.id
        GROUP BY a.id
        HAVING revenue_cents > 3000
        ORDER BY revenue_cents DESC"""):
    print(f"{r['name']:<20} {r['copies']} copies  ${r['revenue_cents'] / 100:.2f}")

print("-- books never ordered (LEFT JOIN ... IS NULL)")
for r in con.execute("""
        SELECT b.title FROM books b
        LEFT JOIN order_items oi ON oi.book_id = b.id
        WHERE oi.book_id IS NULL"""):
    print(r["title"])


def search_books(term: str) -> list[str]:
    """Safe: the term is data, never SQL."""
    rows = con.execute(
        "SELECT title FROM books WHERE title LIKE ? ORDER BY title", (f"%{term}%",))
    return [r["title"] for r in rows]


def search_books_unsafe(term: str) -> list[str]:
    """DON'T DO THIS: the term is pasted into the SQL text."""
    rows = con.execute(f"SELECT title FROM books WHERE title LIKE '%{term}%'")
    return [r["title"] for r in rows]


print("-- search")
print(search_books("earth"))
attack = "' OR 1=1 --"
print("safe   :", search_books(attack))
print("unsafe :", search_books_unsafe(attack))
assert search_books(attack) == []
assert len(search_books_unsafe(attack)) == 5

try:  # foreign keys are enforced because the schema turned the pragma on
    con.execute("INSERT INTO books (author_id, title, isbn, price_cents) VALUES (99, 'x', 'y', 1)")
except sqlite3.IntegrityError as e:
    print("rejected:", e)
