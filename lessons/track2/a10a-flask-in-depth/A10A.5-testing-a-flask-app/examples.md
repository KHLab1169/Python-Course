# Examples for A10A.5

## Worked example: Fixtures and tests for the notes app

The tests for A10A.4's notes package. `conftest.py` builds a fresh app for each test; `login` creates a user and returns a client that's logged in as them, so `test_editing_someone_elses_note_is_a_404` reads like the rule it checks. The route table runs one test per private route; the ownership test checks the database as well as the status. Run with `pytest -v` in the folder that holds `notes/`.

## Example 1: Testing a helper that needs a request

`safe_next` calls `url_for`, which only works inside a request. `app.test_request_context()` provides one without sending a request, so the helper can be tested directly with a table of inputs, much faster than going through the login form for each.
