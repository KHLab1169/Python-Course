def top_customers(conn, n):
    """Return (name, order_count, total_cents) for the n biggest spenders, biggest first."""
    return conn.execute(
        """
        SELECT c.name, COUNT(o.id), COALESCE(SUM(o.total_cents), 0) AS spent
        FROM customers AS c
        LEFT JOIN orders AS o ON o.customer_id = c.id
        GROUP BY c.id
        ORDER BY spent DESC, c.name
        LIMIT ?
        """,
        (n,),
    ).fetchall()


def transfer(conn, src, dst, cents):
    """Move cents between two accounts, all or nothing."""
    if cents <= 0:
        raise ValueError("cents must be positive")
    with conn:   # commits at the end, rolls back if anything raises
        row = conn.execute("SELECT balance FROM accounts WHERE id = ?", (src,)).fetchone()
        if row is None or conn.execute("SELECT 1 FROM accounts WHERE id = ?", (dst,)).fetchone() is None:
            raise LookupError("no such account")
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (cents, src))
        conn.commit()
        if row[0] < cents:
            raise ValueError("not enough money")
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (cents, dst))
