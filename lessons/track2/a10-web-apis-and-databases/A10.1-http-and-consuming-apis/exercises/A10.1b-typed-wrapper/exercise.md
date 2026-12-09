# Typed wrapper

Wrap the client in a class returning typed objects, with mock-based tests.

## Hints

- Make a frozen dataclass for the resource with a from_json classmethod that maps the API's camelCase keys (userId) to Python names (user_id).
- Accept the session in the client's constructor instead of creating it inside each method. That one choice makes the class testable.
- In tests, use unittest.mock.Mock for the session: set session.get.return_value to a Mock with status_code and json, then assert_called_once_with the URL, params and timeout you expect.

## Explanation

Callers get Post objects with real attribute names and types instead of raw dicts, so typos fail loudly and editors can autocomplete. Injecting the session is what makes the tests possible: no network, no patching of module globals. A common mistake is to mock so loosely that nothing is checked; asserting the exact URL, params and timeout is what makes these tests worth having.

## Checklist

- Wrap the client in a class returning typed objects, with mock-based tests
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
