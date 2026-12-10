# Practice: A safe search

Write a search over a books table that a user's text cannot break.

Specification: books_by(conn, text) takes an open sqlite3 connection with a table books (title TEXT, author TEXT, year INTEGER) and returns a list of (title, year) tuples for every book whose author contains text, ignoring case, oldest first.
- Pass the user's text to execute as a parameter (a ? placeholder), never by building the SQL string from it.
- An empty text matches every book.

Example: with the books Emma (Jane Austen, 1815), Persuasion (Jane Austen, 1817) and Dune (Frank Herbert, 1965), books_by(conn, "austen") returns [("Emma", 1815), ("Persuasion", 1817)].

Hint: SQLite's LIKE ignores case for ASCII letters, and || joins strings in SQL.

## Hints

- The query is SELECT title, year FROM books WHERE author LIKE ... ORDER BY year.
- Build the pattern inside SQL: '%' || ? || '%', and pass (text,) as the second argument to execute.
- fetchall() gives the list of tuples.

## Explanation

With a placeholder the database receives the text as a value, so quotes and semicolons in it are just characters; with an f-string, the text becomes part of the SQL and a user can rewrite the query (SQL injection, still one of the most common security bugs). Building the pattern with || inside the SQL keeps the placeholder whole; building it in Python with '%' + text + '%' and passing that as the parameter is just as safe.
