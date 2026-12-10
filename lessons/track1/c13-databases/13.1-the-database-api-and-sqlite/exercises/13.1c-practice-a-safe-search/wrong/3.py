def books_by(conn, text):
    rows = conn.execute("SELECT title, year FROM books WHERE author = ? ORDER BY year", (text,))
    return rows.fetchall()
