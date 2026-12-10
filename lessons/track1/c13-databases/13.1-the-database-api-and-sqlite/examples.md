# Examples for 13.1

## Worked example: Create a table, add rows, ask a question

Give connect a file name such as "pets.db" and the data stays on disk between runs. The ? marks are placeholders: sqlite3 fills them in safely from the tuple you pass.

## Example 1: Create, insert, query

`executemany` inserts every row with one call, and `with conn:` commits them. The SELECT gives rows back as tuples that unpack in the loop. The second query passes the author through a placeholder and reads one row of aggregate results.

## Example 2: Why placeholders matter

Pasted into the string, the typed text rewrote the query so it matched every user: that is SQL injection. With a placeholder the same text is just a name that matches nobody. Placeholders also handle the apostrophe in "o'brien", which would break a hand-built string.
