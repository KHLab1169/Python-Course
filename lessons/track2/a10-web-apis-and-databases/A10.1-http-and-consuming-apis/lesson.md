# HTTP and consuming APIs

Requests and responses, status codes, timeouts, retries with backoff, pagination.

## Idea

Web APIs speak **HTTP**: a client sends a **request** (a method such as GET or POST, a URL, headers, and sometimes a body) and the server returns a **response** (a status code, headers and a body, usually JSON). Status codes are grouped by their first digit: **2xx** success (200 OK, 201 Created, 204 No Content), **3xx** redirects, **4xx** client errors (400 bad request, 401 not authenticated, 403 forbidden, 404 not found, 429 too many requests) and **5xx** server errors (500, 502, 503).

The `requests` library (or `httpx`, which adds async support) makes calls short: `requests.get(url, params=..., timeout=5)`, then `response.raise_for_status()` and `response.json()`. Robust clients add three habits. Always pass a **timeout**, or a stalled server hangs your program forever. **Retry** only failures that can succeed on a second try (connection errors, 429, 502, 503, 504), with **exponential backoff** (wait 0.5 s, 1 s, 2 s...) so you do not hammer a struggling service; never blindly retry a 400 or a non-idempotent POST. Reuse a **Session** for connection pooling and shared headers such as an API key.

Large collections come in **pages**. APIs use page numbers, offsets, or a **cursor** ("next" token or URL) returned with each page. A generator that follows the pages and yields items one by one hides that detail from the rest of your code.

## How

- `r = session.get(url, params={"q": "tea"}, timeout=5)`; `r.status_code`, `r.headers`, `r.json()`.
- `r.raise_for_status()` turns 4xx/5xx into an exception.
- Retry on connection errors and 429/5xx, with backoff; honour a `Retry-After` header.
- `requests.Session()` reuses connections; set `session.headers["Authorization"] = f"Bearer {token}"`.
- Paginate with a generator that follows `next` links or cursors.
- Keep API keys in environment variables, never in code.

## Common mistakes

**No timeout.** A stalled server hangs the program forever. Always pass one.

**Retrying everything.** Retrying a 400 just repeats the error, and retrying a POST may create duplicates. Retry transient failures only.

**Ignoring pagination.** You silently process only the first page.

## Key points

- HTTP: method, URL, headers, body → status code, headers, body.
- Timeouts always; `raise_for_status()` for errors.
- Retry transient failures with exponential backoff.
- Sessions reuse connections; generators hide pagination.
