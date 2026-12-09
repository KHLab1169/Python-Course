# Django-style URL routes

Write resolve(patterns, path). patterns is a list of (route, view_name) pairs in Django's path() syntax; return (view_name, kwargs) for the first route that matches the whole path, or None.

Specification:
- One leading / is removed from path before matching. Routes have no leading /.
- Text outside angle brackets must match exactly. <conv:name> captures a part with a converter; <name> alone means <str:name>.
- Converters: str is one or more characters except /; int is one or more digits, returned as an int; slug is letters, digits, - and _; path is one or more of any character, / included.
- The whole path must match: a missing trailing / or extra text means no match.
- Routes are tried in order and the first match wins.
- An unknown converter such as <float:v> raises ValueError.

Example: resolve([("articles/<int:year>/<slug:title>/", "article")], "/articles/2024/tip-split/") gives ("article", {"year": 2024, "title": "tip-split"}).

## Hints

- Turn each route into a regular expression: escape the plain text with re.escape, and replace each <conv:name> with a named group such as (?P<year>[0-9]+).
- Keep a dictionary from group name to a conversion function (int for int, str for the others) and apply it to m.groupdict() after a match.
- Anchor the pattern with ^ and $ (or use fullmatch) so extra text fails, strip one leading / from the path, and return on the first matching route.

## Explanation

This is how Django's path() works inside: each route compiles to a regular expression with named groups, and converters both restrict what matches and convert the captured text, so views receive an int year instead of a string. Trying routes in order makes the first match win, which is why specific routes go before general ones. Typical slips: forgetting the $ anchor (articles/2024/x/ would match articles/2024/), letting str match a slash, and returning strings for int parts.
