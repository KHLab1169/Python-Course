def books_by(conn, text):
    """(title, year) of books whose author contains text, oldest first."""
    rows = conn.execute(
        "SELECT title, year FROM books WHERE author LIKE '%' || ? || '%' ORDER BY year",
        (text,),
    )
    return rows.fetchall()
