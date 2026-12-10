# Examples for 13.2

## Worked example: From CSV text to a summary query

conn.execute is a shortcut that makes a cursor for you. GROUP BY lets the database do the counting and adding, which is much faster than a Python loop once a table has thousands of rows.

## Example 1: Importing a CSV file and asking questions

`DictReader` reads the header, so each row is a dictionary; the numbers are converted before insertion. `GROUP BY` totals revenue per shop in one query, and `ORDER BY ... LIMIT 1` picks the best seller. `sqlite3.Row` lets the code use column names instead of positions.

## Example 2: Queries as functions behind a menu

Each question is a small function that takes parameters, so it is easy to test and reuse. The dictionary maps a typed choice to a function, which avoids a long if/elif chain; `get` with a default handles unknown choices.
