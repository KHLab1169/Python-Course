# Fixtures and temporary files

Fixtures, scope, conftest.py, tmp_path and monkeypatch.

## Idea

**Fixtures** provide the things tests need: data, objects, temporary files, database connections. A fixture is a function decorated with `@pytest.fixture`; a test asks for it simply by naming it as a parameter, and pytest calls the fixture and passes in the result. Fixtures can use other fixtures, building up setups from small parts.

Cleanup is built in: a fixture that `yield`s its value runs the code after `yield` when the test finishes, pass or fail, like a context manager. **Scope** controls how often a fixture runs: `function` (the default, fresh for each test), `module`, or `session` (once for the whole run, good for expensive setup like starting a server). Fixtures shared by many test files go in a `conftest.py`, which pytest loads automatically; no import needed.

pytest ships with useful built-in fixtures. `tmp_path` gives each test its own empty temporary folder as a `Path`, so file tests never touch real files or each other. `monkeypatch` temporarily changes environment variables, attributes or dictionary entries and undoes the change after the test. `capsys` captures what the code printed.

## How

- `@pytest.fixture def account(): return Account(100)`; a test takes `account` as a parameter.
- `yield value` then cleanup code; it runs even when the test fails.
- `@pytest.fixture(scope="session")` for expensive, read-only setup.
- Shared fixtures in `conftest.py` at the test folder's root.
- Built-ins: `tmp_path`, `monkeypatch.setenv/setattr/delenv`, `capsys.readouterr()`.

## Common mistakes

**Tests that share mutable state.** Order starts to matter. Use function-scoped fixtures for anything tests change.

**Writing to real files or env vars in tests.** Use `tmp_path` and `monkeypatch`.

**Importing fixtures from `conftest.py`.** Not needed: pytest finds them by name.

## Key points

- Fixtures supply test dependencies by parameter name.
- `yield` fixtures clean up after the test, pass or fail.
- Scope controls reuse; share fixtures through `conftest.py`.
- `tmp_path`, `monkeypatch` and `capsys` isolate tests from the outside world.
