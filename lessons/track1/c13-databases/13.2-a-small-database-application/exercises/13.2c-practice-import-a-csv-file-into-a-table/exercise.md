# Practice: Import a CSV file into a table

Write the import step of a small database application: read a CSV file and load the good rows into a table.

Specification: import_scores(conn, path) reads the CSV file at path, whose first line is the header name,score, and returns the number of rows inserted.
- Create the table scores (name TEXT, score INTEGER) if it does not exist.
- Skip a row if its name is empty after stripping spaces, or if its score is not a whole number from 0 to 100.
- Insert all good rows in one transaction (commit once at the end) using executemany.

Then best(conn) returns (name, score) of the highest score, the first name alphabetically on a tie, or None for an empty table.

Example: a file with the rows ada,90 / bob,abc / cy,75 inserts 2 rows, and best(conn) returns ("ada", 90).

## Hints

- csv.DictReader(f) gives each row as a dict keyed by the header: row['name'], row['score'].
- raw.isdecimal() is True only for whole numbers without a sign or a point; then check int(raw) <= 100. (raw.isdigit() is not enough: it also accepts characters such as ², which int() refuses.)
- Collect good rows in a list, then conn.executemany('INSERT INTO scores VALUES (?, ?)', good) and conn.commit(). For best: ORDER BY score DESC, name LIMIT 1 and fetchone().

## Explanation

Real data files always contain some bad rows, so an import validates each row and reports how many it kept rather than stopping at the first problem. executemany with one commit is far faster than committing row by row, and it makes the import all-or-nothing. Without the commit, another connection (or the next run of the program) sees an empty table, which is why the last test opens a second connection. ORDER BY score DESC, name makes the tie-break explicit; without it SQLite may return either row.
