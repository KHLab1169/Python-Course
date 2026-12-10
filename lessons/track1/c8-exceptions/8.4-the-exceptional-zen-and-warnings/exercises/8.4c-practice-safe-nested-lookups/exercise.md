# Practice: Safe nested lookups

Write get_path(data, path, default=None) that follows a dotted path through nested dictionaries and lists, asking forgiveness rather than permission.

Specification:
- path is a string like "user.emails.0": keys separated by dots.
- A part made only of digits is used as a list index (convert it with int); other parts are dictionary keys.
- If any step fails with KeyError, IndexError or TypeError, return default.

Examples:
- get_path({"user": {"name": "Ada"}}, "user.name") returns "Ada"
- get_path({"user": {"emails": ["a@x.org"]}}, "user.emails.0") returns "a@x.org"
- get_path({"user": {}}, "user.name", "?") returns "?"

Edge cases: an index past the end, or indexing into a number, returns default.

## Hints

- Split the path on dots and walk through it, replacing current at each step.
- Use int(part) when part.isdigit(), so list indexes work.
- Wrap the whole loop in one try and catch the three exception types together.

## Explanation

Asking forgiveness keeps the happy path short: walk the structure and handle any failure in one place. Checking every step first (is it a dict? is the key there? is it a list? is the index in range?) takes far more code and still misses cases.
