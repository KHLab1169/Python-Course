# Typed wrapper

Wrap the client in a class returning typed objects, with mock-based tests.

Call the class `PlaceholderClient(session=...)`. Its `post(post_id)` returns a `Post` with the fields id, user_id, title and body, and `posts_by(user_id)` returns a list of them. A 404 or a server error raises an exception.

## Hints

- Make a frozen dataclass for the resource with a from_json classmethod that maps the API's camelCase keys (userId) to Python names (user_id).
- Accept the session in the client's constructor instead of creating it inside each method. That one choice makes the class testable.
- In tests, use unittest.mock.Mock for the session: set session.get.return_value to a Mock with status_code and json, then assert_called_once_with the URL, params and timeout you expect.

## Explanation

Callers get Post objects with real attribute names and types instead of raw dicts, so typos fail loudly and editors can autocomplete. Injecting the session is what makes the tests possible: no network, no patching of module globals. A common mistake is to mock so loosely that nothing is checked; asserting the exact URL, params and timeout is what makes these tests worth having.

## Checklist

- Wrap the client in a class returning typed objects, with mock-based tests
- The API's camelCase keys become snake_case attributes on a frozen dataclass
- The client takes its session in the constructor, and the tests use a mock session with no network
- The code is split into functions with clear names, and has no leftover debug prints
