# Testing a Flask app

Test a whole Flask app quickly and thoroughly: fixtures built on the app factory, a fresh database for every test, a fixture that returns logged-in clients, tables of routes for access rules, and the one test that keeps CSRF protection honest.

## Idea

Flask's **test client** sends requests straight into the app, with no server and no browser, so hundreds of tests run in seconds. The client keeps cookies between requests like a browser does, which means a client that has logged in stays logged in. A10B and A10C will test apps through a real browser; most of an app's behaviour is cheaper to test here, and the browser tests are kept for what only a browser shows.

**Fixtures built on the factory.** An `app` fixture calls `create_app(TestingConfig)` and creates the tables in its in-memory database; a `client` fixture asks for `app`. Every test gets a new app and an empty database, so tests can run in any order and in parallel (A8B.5). Put these fixtures in `conftest.py`, where every test file finds them.

**Factory fixtures for users.** Many tests need "a client logged in as someone". A fixture can return a function: `login("ada")` creates the user, logs a fresh client in, checks the login worked, and returns the client. Two calls give two independent people, which is exactly what ownership tests need.

**Tables for access rules.** Access rules are the easiest thing to break by accident: one route added without `@login_required`. A parametrized test that lists every private route and checks that a logged-out visitor is sent to the login page catches it, and the list itself documents the rule.

**Test through the app, check through the database.** After a POST, check the response (status, redirect, page text) and also, inside `app.app_context()`, what's really stored. A refused edit that still changed the row is a serious bug that the response alone can't show.

**Keep CSRF honest.** `TestingConfig` switches CSRF off so tests can post forms directly. One test turns it back on for its own app and checks that a form without a token is refused, so a configuration mistake that disables it in production can't go unnoticed.

## How

- `conftest.py`: `app` (factory plus `db.create_all()` in `app.app_context()`), `client`, and a `login` factory fixture.
- `client.post("/notes", data={...})`; `follow_redirects=True` to land on the final page.
- `r.status_code`, `r.headers["Location"]`, `r.text`, `r.get_json()`.
- `with app.app_context(): db.session.get(Note, 1)` to check what's stored.
- `@pytest.mark.parametrize("method, path", [...])` for access rules.
- Helpers that need `url_for` outside a request: `with app.test_request_context(): ...`.
- `pytest --cov=notes --cov-report=term-missing` shows lines no test reaches.

## Common mistakes

**One app for the whole session.** A module-level app or a session-scoped fixture shares the database between tests, so results depend on order. Build a fresh app per test; with an in-memory database it's fast.

**Only checking the status code.** A 302 after a refused edit looks like success. Check where it redirects, and check the database.

**Logging in through the form in every test by hand.** It hides what each test is about and repeats the password everywhere. Put it in a fixture.

**Asserting on whole pages.** A test that compares the entire HTML breaks when anyone changes a heading. Check the parts the test is about.

## Key points

- The test client is fast and keeps cookies; most app tests belong here, not in a browser.
- A fresh app and empty database per test, from fixtures in `conftest.py`.
- Factory fixtures like `login("ada")` give independent, logged-in clients.
- Tables of routes keep access rules from slipping; check stored data, not just responses.
- One test with CSRF on.
