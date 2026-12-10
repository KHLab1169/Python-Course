# A small database application

Importing data from a file into a table, then writing queries that answer real questions.

## Idea

A real database application usually has three parts: **getting data in** (importing a file or reading user input), **asking questions** (queries), and **presenting answers**. This lesson puts them together: read a CSV file with the `csv` module, load it into an SQLite table, and let SQL do the work of filtering, sorting, grouping and totalling.

SQL shines at questions that would take several loops in Python. `GROUP BY` collects rows that share a value and lets you compute `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` per group. `ORDER BY ... DESC LIMIT 3` gives a top three. `WHERE` filters rows before grouping and `HAVING` filters groups after. Learning a handful of these clauses pays off in every job that touches data.

Convert values to the right type on the way in. CSV files contain only text, so `"1762949"` must become the number `1762949` before insertion, or sorting and arithmetic will treat it as text ("9" sorts after "10"). Declaring column types in `CREATE TABLE` documents your intent, and converting in Python makes it certain.

## How

- `csv.DictReader(file)` gives each row as a dictionary keyed by the header line.
- Convert numbers with `int()` or `float()` before inserting.
- `GROUP BY col` with `COUNT(*)`, `SUM(x)`, `AVG(x)`; `HAVING` filters groups.
- `ORDER BY x DESC LIMIT n` for top-n lists.
- Keep each query in a small function with parameters, so the menu or UI just calls functions.
- `conn.row_factory = sqlite3.Row` makes results readable by column name.

## Common mistakes

**Inserting numbers as text.** "100" sorts before "9" and cannot be summed reliably. Convert with `int()` or `float()` first.

**Opening CSV files without `newline=""`.** On some systems you get blank rows. The csv documentation recommends `newline=""`.

**Doing in Python what SQL does better.** Fetching every row to total them in a loop is slow for big tables. Let `SUM` and `GROUP BY` do it.

**Using `WHERE` to filter on an aggregate.** `WHERE COUNT(*) > 2` is an error; filter groups with `HAVING`.

## Key points

- Import with `csv.DictReader`, converting values to the right types.
- `GROUP BY` with `COUNT`, `SUM` and `AVG` answers per-category questions in one query.
- `ORDER BY ... DESC LIMIT n` gives top-n lists.
- Wrap each query in a function with parameters and connect a menu or UI to them.
