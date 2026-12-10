# Import a CSV

Load a CSV of foods and calories into an SQLite table with executemany.

## Hints

- Read the file with csv.reader and skip the header row with next(reader).
- Turn each row into a tuple (name, int(calories)) and collect them in a list.
- executemany with "INSERT INTO foods VALUES (?, ?)" adds them all; SELECT COUNT(*) FROM foods confirms how many arrived.

## Explanation

Converting calories with int() before inserting means the database can sort and compare them as numbers; stored as text, "95" would sort after "245". fetchone()[0] pulls the single number out of the single row COUNT returns. Opening CSV files with newline="" is what the csv module documentation asks for.
