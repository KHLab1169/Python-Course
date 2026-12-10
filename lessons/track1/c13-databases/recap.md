# Recap: Databases

## Summary

- A database stores rows in tables and answers questions written in SQL.
- sqlite3 is built into Python and keeps a whole database in one file (or in memory).
- connect, then execute SQL, then commit to save changes and close when done.
- Always pass values with ? placeholders, never by building the SQL string yourself.
- Let the database do sorting, filtering, counting and adding with ORDER BY, WHERE and GROUP BY.

## Functions

| Call | What it does |
| --- | --- |
| sqlite3.connect(filename) | Opens or creates a database; ":memory:" makes a temporary one. |
| conn.cursor() | Creates a cursor for running SQL and reading results. |
| cursor.execute(sql, params) | Runs one SQL statement with values for the ? placeholders. |
| cursor.executemany(sql, rows) | Runs the same statement once for each row of values. |
| cursor.fetchone() / fetchall() | Returns the next row, or all remaining rows. |
| conn.commit() | Saves the changes made since the last commit. |
| conn.close() | Closes the database connection. |
| CREATE TABLE / DROP TABLE | Makes a new table, or removes one. |
| INSERT INTO ... VALUES (?, ?) | Adds a row. |
| SELECT ... WHERE ... ORDER BY | Reads rows that match a condition, in order. |
| GROUP BY with COUNT(*) and SUM() | Summarises rows by a shared value. |
| LIKE '%text%' | Matches text that contains a fragment. |
| csv.reader / csv.DictReader | Reads CSV files as lists or dictionaries. |

## Next

Your data now lives in files and databases on one computer; the next chapter connects programs across a network.
