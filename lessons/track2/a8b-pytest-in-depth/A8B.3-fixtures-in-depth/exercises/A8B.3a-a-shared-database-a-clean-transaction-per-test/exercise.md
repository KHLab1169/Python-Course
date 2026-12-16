# A shared database, a clean transaction per test

A library app keeps books in SQLite: add_book(db, title, copies), lend(db, title) (one fewer copy; LookupError when none are left) and copies(db, title). Creating the database and its schema is the slow part in real projects, so do it once per session, and give each test a clean view of it.

Write a session-scoped fixture that creates the database file (under tmp_path_factory) with its schema and a few books, and a function-scoped db fixture that starts a transaction and rolls it back after the test. Write at least four tests, including two that change the same book, and show they pass in any order.

Put the CREATE TABLE statement in a constant called SCHEMA, next to the three functions in library.py.

## Hints

- sqlite3.connect(path, isolation_level=None) leaves transactions to you: run "BEGIN" in the db fixture, yield the connection, then "ROLLBACK".
- The functions under test must not commit, or the rollback can't undo their changes. That is also good design: the caller decides when a unit of work is complete.
- Check that order doesn't matter: run each test alone by its node id, then all of them. Lesson 6 adds pytest-randomly, which shuffles the order on every run.
- --setup-show shows the session fixture built once and db built for every test.

## Explanation

The expensive part, schema and seed data, is built once, while every test still starts from exactly the same books because its changes are rolled back. That is why two tests can both lend the last copy of a book without seeing each other. The rule that the code under test never commits is what makes the trick work, and it's how many real projects test against a database.

## Checklist

- The schema and seed data are created once per session, under tmp_path_factory
- The db fixture begins a transaction and rolls it back after every test
- The library functions don't commit
- At least four tests, two of them changing the same book
- The tests pass in any order, and --setup-show shows the scopes
