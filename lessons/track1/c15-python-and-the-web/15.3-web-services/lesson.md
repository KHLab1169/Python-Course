# Web services

Calling JSON APIs over HTTP with requests, reading the results, and returning JSON from your own Flask route.

## Idea

A **web service** (or API) is a web address that returns data for programs instead of pages for people, usually as **JSON**. Weather, maps, payments, translations and most modern apps work by calling such services. Using one is simply an HTTP request whose response body is JSON text, which Python turns into dictionaries and lists.

The **requests** library makes this pleasant: `requests.get(url, params={...}, timeout=10)` builds the query string for you, `response.status_code` and `response.raise_for_status()` handle errors, and `response.json()` parses the body. Sending data is `requests.post(url, json={...})`. Many APIs need a key, which goes in a header or parameter and should be read from an environment variable, never written into your code.

The other side is just as easy: a Flask route that returns a dictionary sends it as JSON with the right `Content-Type`. Your web app can then serve both humans (HTML pages) and programs (JSON endpoints) from the same data.

## How

- `requests.get(url, params={"q": "tea"}, timeout=10)`; `requests.post(url, json=data, timeout=10)`.
- `response.raise_for_status()` raises for 4xx and 5xx codes; `response.json()` parses JSON.
- Catch `requests.RequestException` for network problems (it covers connection errors and timeouts).
- Read API keys from `os.environ`; send them as documented (often a header).
- In Flask, return a dictionary or `jsonify(...)` to send JSON.
- Respect rate limits and cache answers that do not change often.

## Common mistakes

**No timeout.** `requests.get(url)` can wait forever. Always pass `timeout=`.

**Calling `.json()` without checking the status.** An error page may not be JSON. Call `raise_for_status()` first.

**Putting API keys in your code.** They end up on GitHub. Read them from environment variables or a config file kept out of version control.

**Building query strings by hand.** Spaces and accents break the URL. Use `params=`.

## Key points

- Web services return data (usually JSON) for programs.
- `requests.get(..., params=..., timeout=...)`, `raise_for_status()` and `.json()` cover most calls.
- Catch `requests.RequestException` subclasses for network problems; keep keys in environment variables.
- A Flask route that returns a dictionary is a JSON API.
