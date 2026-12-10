# Examples for A8.2

## Worked example: A fixture built on tmp_path

A fixture is a function whose return value pytest passes to any test that names it as a parameter. tmp_path is a built-in fixture that gives every test its own empty folder, so tests never share files. Run times vary.

## Example 1: Fixtures with cleanup, tmp_path and monkeypatch

Each test got a fresh file in its own temporary folder from `tmp_path`, and the `log` fixture from `conftest.py` was available without importing it; its cleanup line printed after each test that used it (`-s` shows prints). The third test proves `monkeypatch` undid the environment change.

## Example 2: Fixture scope: how often setup runs

The session-scoped "database" was built once for all four tests, while each test got a brand-new empty cart, which is why every cart had exactly one item. Use wide scopes only for setup that tests do not modify.
