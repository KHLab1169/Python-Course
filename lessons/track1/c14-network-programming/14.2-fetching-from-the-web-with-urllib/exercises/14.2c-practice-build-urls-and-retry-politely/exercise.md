# Practice: Build URLs and retry politely

Two helpers every program that talks to a web API needs.

Specification:
- api_url(base, path, params) joins base and path with exactly one / between them, and adds params (a dict) as a query string with urllib.parse.urlencode, keys in the order given. An empty dict adds no ?.
- retry_delays(attempts, first=1.0, limit=30.0) returns the list of seconds to wait before each retry: first, then doubling each time, but never more than limit. attempts is the number of retries; 0 gives [].

Examples:
- api_url("https://api.example.com/", "/v1/search", {"q": "tea pot", "page": 2}) returns "https://api.example.com/v1/search?q=tea+pot&page=2"
- retry_delays(5, 1, 10) returns [1, 2, 4, 8, 10]

## Hints

- Strip the slashes where the parts meet: base.rstrip("/") + "/" + path.lstrip("/").
- urlencode(params) escapes spaces, & and non-ASCII characters for you; add it after a ? only if params is not empty.
- retry_delays: first * 2 ** i for each retry i, passed through min(..., limit).

## Explanation

Gluing strings for URLs breaks on the first value containing a space, & or an accented letter; urlencode escapes them so the server reads what you meant. Exponential back-off with a cap is the polite way to retry: a struggling server gets more breathing room each time instead of a flood of instant retries. Production clients also add random jitter so thousands of clients do not retry at the same moment.
