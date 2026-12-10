# Fetching from the web with urllib

Opening URLs, reading the response, handling errors, and downloading a file.

## Idea

Most network work today is **HTTP**: the protocol of the web. A client sends a **request** (a method like GET, a URL and some headers) and the server sends back a **response** with a **status code**, headers and a body. `200` means OK, `404` not found, `500` a server error. Python's built-in `urllib.request` can make these requests with no extra installs.

`urlopen(url)` sends a GET request and returns a response object you use in a `with` block. `response.status` is the code, `response.headers` the headers, and `response.read()` the body as bytes, which you decode to text. For downloads, read the bytes and write them to a file opened in binary mode.

The network fails in many ways, so handle errors. `urllib.error.HTTPError` means the server answered with an error status (it has a `.code`); `URLError` means it could not be reached at all (no connection, wrong host name). Always pass a `timeout` so a dead server cannot freeze your program forever.

## How

- `from urllib.request import urlopen`; `with urlopen(url, timeout=10) as response:`.
- `response.status`, `response.headers["Content-Type"]`, `response.read().decode("utf-8")`.
- `HTTPError` (server replied with an error code; check `.code`) and `URLError` (could not connect).
- Catch `HTTPError` before `URLError`, because it is a subclass of it.
- `urllib.parse.urlencode({"q": "tea"})` builds query strings safely.
- For anything beyond simple GETs, the `requests` library (lesson 15.3) is friendlier.

## Common mistakes

**No timeout.** A server that never answers freezes the program. Always pass `timeout=`.

**Catching URLError before HTTPError.** The HTTPError branch never runs. Put the more specific one first.

**Treating the body as text without decoding.** `read()` returns bytes. Decode with the right encoding (usually UTF-8).

**Writing downloads in text mode.** Images and archives get corrupted. Open the file with `"wb"`.

## Key points

- HTTP: a request (method, URL, headers) and a response (status, headers, body).
- `urlopen(url, timeout=...)` fetches a URL; `read()` gives bytes to decode or save.
- Handle `HTTPError` (error status) and `URLError` (no connection).
- Download by writing the response bytes to a file opened in `"wb"` mode.
