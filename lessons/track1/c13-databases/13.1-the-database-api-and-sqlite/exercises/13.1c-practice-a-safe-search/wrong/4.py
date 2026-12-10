def books_by(conn, text):
    cur = conn.cursor()
    cur.execute("SELECT title, year FROM books WHERE author LIKE '%" + text + "%' ORDER BY year")
    return cur.fetchall()
