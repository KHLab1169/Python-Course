# Practice: Match a route like Flask does

A web framework decides which function handles a request by matching its path against routes such as /users/<name>. Write that matcher.

Specification: match(route, path) returns a dict of the values captured by the <...> parts, or None if the path does not match.
- Both are split on /. They match when they have the same number of parts and every fixed part is equal.
- A part <name> captures any non-empty text. A part <int:name> captures only digits, stored as an int.
- A trailing / is ignored on both, so /about and /about/ match.

Examples:
- match("/users/<name>", "/users/ada") returns {"name": "ada"}
- match("/posts/<int:id>", "/posts/42") returns {"id": 42}
- match("/posts/<int:id>", "/posts/latest") returns None

## Hints

- Remove a trailing / with rstrip("/") and split both strings on "/"; different lengths mean no match.
- Walk the two lists together with zip. A part like <int:id> can be split with pattern[1:-1].rpartition(":"), which gives ("int", ":", "id"), or ("", "", "name") for <name>.
- part.isdigit() checks an int capture; return None as soon as anything does not fit.

## Explanation

This is a simplified version of what Flask (through Werkzeug) does for @app.route("/posts/<int:id>"): the captured values become the view function's arguments, already converted, and a path that does not convert gives a 404 instead of a crash inside your view. zip stops at the shorter list, which is why the length check must come first; without it /users would match /users/<name>.
