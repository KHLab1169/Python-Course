# Async fetcher

Fetch 30 URLs concurrently with httpx, a Semaphore limit and per-request timeouts.

Write it as async def fetch_all(urls), which returns a list of (url, outcome) pairs in the order of urls, where the outcome says what happened in your own words, such as "200" or "timeout". Keep at most 5 requests open at once, and start the program under if __name__ == "__main__".

## Hints

- Create one httpx.AsyncClient for all requests and gather one coroutine per URL. Without a limit, all 30 requests start at once.
- An asyncio.Semaphore(5) used with async with inside each coroutine caps how many requests are in flight. Pass timeout= to client.get for a per-request limit.
- Catch httpx.TimeoutException and other httpx.HTTPError per URL and return an outcome, so one bad URL cannot cancel the rest. To test offline, run http.server in a background thread with slow and hanging paths.

## Explanation

The semaphore lets 30 tasks exist but only 5 talk to the server at once; the test server's peak counter proves the limit held. Catching errors inside each task keeps gather from failing as a whole. One shared client reuses connections, which matters for real sites. Note the local server's request_queue_size: the default backlog of 5 drops bursts of connections and looks like random timeouts.

## Checklist

- Fetch 30 URLs concurrently with httpx, a Semaphore limit and per-request timeouts
- One AsyncClient is shared by all requests, and a Semaphore keeps at most 5 in flight
- A slow or failing URL is reported on its own line and doesn't stop the others
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
