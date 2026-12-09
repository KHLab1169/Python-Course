def books_by(conn, text):
    rows = conn.execute("SELECT title, year FROM books WHERE author LIKE '%' || ? || '%'", (text,))
    return rows.fetchall()
