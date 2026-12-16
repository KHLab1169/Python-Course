# Every test against both stores

A notes app keeps notes in a store with add(text) (returns a new id), get(id) (the text, or None) and delete(id) (True if it was there). Write two stores that behave the same: MemoryStore keeps a dict, and SqliteStore keeps a table in a SQLite database file.

Then write one set of tests that runs against both, using a parametrized fixture: at least ids that are never reused after a delete, get of a missing id, and deleting twice. Give the fixture readable ids, so the report says [memory] and [sqlite].

MemoryStore() takes no arguments, and SqliteStore(path) takes the path of its database file.

## Hints

- @pytest.fixture(params=["memory", "sqlite"]) and request.param inside the fixture choose which store to build.
- Give SqliteStore its file under tmp_path, so every test starts from an empty database and nothing is left behind.
- A fixture can yield the store and close the connection afterwards.
- With INTEGER PRIMARY KEY AUTOINCREMENT, SQLite never reuses an id; make MemoryStore keep a counter so it behaves the same way.

## Explanation

The same tests now prove that both stores honour one contract, which is what lets the app swap one for the other. Writing the tests first against MemoryStore and then adding "sqlite" to params is a quick way to find where a new implementation differs: here, the id reuse rule. The yield in the fixture closes the database even when a test fails.

## Checklist

- MemoryStore and SqliteStore both have add, get and delete
- One fixture with params builds either store, with readable ids
- SqliteStore's database lives under tmp_path and is closed after each test
- At least three tests, each run against both stores, and the run passes
