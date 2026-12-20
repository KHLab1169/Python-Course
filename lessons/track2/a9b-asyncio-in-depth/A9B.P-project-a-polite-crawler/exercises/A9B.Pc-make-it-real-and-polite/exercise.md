# Make it real and polite

Turn the crawler into a command-line tool that crawls a real site politely. Run it on your own computer against a site you own or a local test server, not someone else's site.

- A real fetch: httpx.AsyncClient with a timeout, returning the links on each page (parse them with html.parser from the standard library, keep only links on the same host, and drop #fragments).
- Politeness: check robots.txt with urllib.robotparser before fetching a page, and use the RateLimiter from A9B.4 as well as the concurrency limit.
- A command line: python crawler.py URL --limit 4 --rate 5 --timeout 10, printing a summary (pages ok, timeouts, errors) and writing the full report as JSON.
- Your tests from the previous steps still pass, because the crawler still takes fetch as a parameter.

## Hints

- Write make_fetch(client, limiter, robots) that returns an async def fetch(url) closing over them, and pass it to crawl_report unchanged.
- urljoin(base, href) turns relative links into absolute ones, and urlsplit(url).netloc tells you the host.
- For a local test site, python -m http.server in a folder of a few HTML files that link to each other is enough.

## Explanation

Because the crawler only ever sees a fetch function, making it real is a matter of writing one more fetch: the concurrency, the duplicates and the error handling are already tested. Politeness is part of being correct for a crawler: robots.txt tells you what the owner allows, and a rate limit keeps you from looking like an attack, however fast your code could go.

## Checklist

- fetch uses httpx.AsyncClient with a timeout and returns same-host links without fragments
- robots.txt is respected, and the rate limit and the concurrency limit both apply
- The command line takes the URL, limit, rate and timeout, prints a summary and writes the JSON report
- The tests from A9B.Pa and A9B.Pb still pass, using the fake site
- Crawled only a site you own or a local test server
