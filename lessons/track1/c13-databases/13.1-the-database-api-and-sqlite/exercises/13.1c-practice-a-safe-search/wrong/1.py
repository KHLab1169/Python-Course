def books_by(conn, text):
    rows = conn.execute(f"SELECT title, year FROM books WHERE author LIKE '%{text}%' ORDER BY year")
    return rows.fetchall()
