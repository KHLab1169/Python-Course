# Fixtures in depth

Choose a fixture's scope on purpose and read the ScopeMismatch error, know the order teardown runs in, replace a pile of similar fixtures with one factory fixture, and use conftest.py at several levels, overriding a fixture where a folder needs something different.

## Idea

A8.2 introduced fixtures: a function that builds what a test needs, found by its name, with `yield` for cleanup. In a large suite, fixtures are most of the test code, so how they are shaped decides whether the suite stays fast and readable.

**Scope is how long a fixture's value lives.** The default, `function`, builds a fresh value for every test. `module` builds one per test file, `package` one per folder, `session` one for the whole run. A wider scope is faster but shared: if one test changes a session-scoped object, every later test sees the change. Use wide scopes for expensive things tests only read (a started server, a loaded model, a database schema) and give each test its own cheap layer on top (a transaction rolled back afterwards).

**A fixture can only use fixtures that live at least as long.** A session fixture that asks for `tmp_path` (function scope) fails with **ScopeMismatch**: the session value would outlive the folder it depends on. Use the wider built-in (`tmp_path_factory`) or narrow your fixture's scope.

**Teardown runs in reverse.** pytest builds the fixtures a test needs, dependencies first, and runs their code after `yield` in the opposite order, after the test finishes, even when it fails. If a setup step raises, the steps already done are still torn down. A fixture that opens a connection and then creates a table drops the table before closing the connection, as it should.

**Factory fixtures replace near-copies.** When tests need several slightly different objects (an admin user, a user with no email, two users in one team), five fixtures named `admin_user`, `user_without_email` and so on multiply quickly. Instead, a fixture can return a function: `make_user(name="ann", admin=True)`. The factory can keep a list of what it made and clean all of it up after `yield`.

**conftest.py at several levels.** A `conftest.py` applies to its folder and everything below it. Put shared fixtures in `tests/conftest.py`, and folder-specific ones lower down. A fixture defined lower down with the same name **overrides** the higher one for that folder, and can even ask for the one it overrides by using the same name as a parameter. `autouse=True` makes a fixture apply without being requested: use it only for things every test in that folder truly needs, such as resetting global state, because it's invisible in the test's signature.

## How

- `@pytest.fixture(scope="session")`, `"module"`, `"package"`, or the default `"function"`.
- Session-scoped temporary folders: `tmp_path_factory.mktemp("data")`.
- `yield value` then cleanup; cleanup runs in reverse order of setup, even after a failure.
- Factory: `def make_user(): made = []; def make(**kw): ...; yield make; then clean up made`.
- `tests/conftest.py` for shared fixtures; `tests/api/conftest.py` can override one by name.
- `@pytest.mark.usefixtures("clean_db")` on a test or class that needs a fixture's effect but not its value.
- `pytest --fixtures` lists every fixture available, with its docstring; `pytest --setup-show` shows when each one is built and torn down.

## Common mistakes

**A wide scope on something tests change.** Tests then pass or fail depending on which ran first. Share only what is read; give each test its own copy of anything it writes.

**Fixing ScopeMismatch by widening everything.** Making every fixture session-scoped silences the error and shares state between all tests. Choose the scope from what the value is, not from what the error says.

**A fixture for every variation.** Ten fixtures that differ in one field are a factory waiting to happen.

**Hidden autouse fixtures.** A test that depends on something it never names is hard to read and hard to move. Prefer naming fixtures in the signature; keep autouse for genuine every-test housekeeping.

## Key points

- Scope = lifetime: function (default), module, package, session.
- A fixture can only use fixtures with the same or a wider scope; ScopeMismatch tells you which.
- Teardown runs after the test, in reverse order of setup, even when the test fails.
- Factory fixtures return a function and clean up everything it made.
- conftest.py applies to its folder and below; lower definitions override higher ones.
- `--setup-show` and `--fixtures` show what pytest is doing.
