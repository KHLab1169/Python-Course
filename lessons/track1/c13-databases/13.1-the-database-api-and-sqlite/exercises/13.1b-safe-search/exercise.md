# Safe search

Ask for an author and print their books using a ? placeholder. Explain what could go wrong with string formatting.

## Hints

- Set up a small books table first (in memory is fine), then ask for the author with input().
- Pass the author as a separate argument: cur.execute("SELECT ... WHERE author = ?", (author,)). Note the comma that makes it a one-item tuple.
- If fetchall() returns an empty list, print a friendly message. For the explanation, think about what happens if someone types a quote character into an f-string query.

## Explanation

Building SQL with f-strings lets the user's text become part of the command, which is called SQL injection and is one of the most common security bugs. With a placeholder, the database receives the command and the data separately. The comma in (author,) is easy to forget; without it Python passes a plain string and sqlite3 complains about the number of bindings.
