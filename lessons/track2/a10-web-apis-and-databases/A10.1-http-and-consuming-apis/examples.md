# Examples for A10.1

## Worked example: A request, a timeout and a status code

requests does not raise on a 404: you must check status_code, r.ok or call r.raise_for_status(). Without timeout= a request to a hung server can wait forever.

## Example 1: A client with timeouts, retries and backoff, against a local flaky server

The server returned 503 twice; the client waited with doubling delays and succeeded on the third try. The 404 was not retried, because asking again cannot help: `raise_for_status` turned it into an HTTPError whose response still carries the error body.

## Example 2: Following pages with a generator

The generator followed each `next` link until there was none, yielding items one at a time; callers just see a stream of orders and never deal with cursors. Because it is lazy, a caller that stops early (say, after the first match) never fetches the remaining pages.
