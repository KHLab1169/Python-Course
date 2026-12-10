# Download

Download a file to disk and print its size, handling a bad URL with a clear message.

## Hints

- urllib.request.urlretrieve(url, filename) downloads a file in one call.
- Wrap it in try and except. HTTPError means the server sent an error code such as 404; URLError means the server could not be reached.
- Catch HTTPError before URLError, because HTTPError is a kind of URLError. Use os.path.getsize() for the size.

## Explanation

The else block runs only when no exception happened, so the size is reported only for a real download. The order of the except clauses matters: HTTPError is a subclass of URLError, so if URLError came first it would also catch the 404 and give a less helpful message.
