# Public API client

Call a public JSON API with timeouts, status checks, retries with backoff and pagination.

Write `get_json(session, url, params=None)`, which fetches one address through a requests session and raises an error when it has to give up, and `fetch_all(session, path, page_size=20)`, which gives every item from all pages. Wait between tries with `time.sleep`.

## Hints

- Split the job in two: one function that fetches a single URL reliably (timeouts, status checks, retries), and a generator that asks for page after page.
- Retry only what can succeed on a second try: connection errors, timeouts, 429 and 5xx. A 404 or 400 should fail straight away. Sleep backoff * 2 ** attempt between tries.
- jsonplaceholder pages with _page and _limit. Stop when a page comes back empty or shorter than the limit. Test offline with a fake session whose get() returns canned responses.

## Explanation

get_json separates transient failures (retry with exponential backoff) from permanent ones (fail immediately), so a typo in a URL does not cost you four slow attempts. fetch_all is a generator, so callers can stop early without downloading every page. The fake session asserts that a timeout is always passed, which catches the most common production bug in API clients: a request with no timeout that hangs forever.

## Checklist

- Call a public JSON API with timeouts, status checks, retries with backoff and pagination
- Only connection errors, timeouts, 429 and 5xx are retried, with growing waits; a 404 fails at once
- Pagination stops at the last page, and every request has a timeout
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
