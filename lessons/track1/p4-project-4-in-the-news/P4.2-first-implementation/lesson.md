# First implementation

Fetch one feed and print the headlines in the terminal.

## Idea

The first implementation does one thing end to end: fetch one feed and print its headlines in the terminal. That proves the hard parts work (downloading, parsing, handling dates) before any design for multiple sources is added. Write it as small functions: one that downloads text, one that parses it into items, and one that prints them.

Networks and feeds fail in predictable ways: the server is down (URLError), returns an error page (HTTPError), or sends something that is not valid XML (ET.ParseError). Catch those specific errors and report them clearly, so one broken feed does not crash the whole program. Do not catch everything: a typo in your own code should still show up as an error.

To develop without hammering a real site, test against a local copy of a feed. Saving one real feed to a file, or serving it locally, lets you run the program a hundred times while you work.

## How

- `fetch(url) -> str`, `parse(text) -> list of items`, `show(items)`: three small functions.
- Catch `URLError`/`HTTPError` around the download and `ET.ParseError` around parsing.
- Pass a timeout to every request.
- Develop against a saved or locally served feed.
- Print the source name with any error so you know which feed failed.

## Common mistakes

**Catching every exception.** Bugs in your own code get hidden. Catch the network and parse errors you expect.

**Testing against a live site constantly.** You may get blocked. Use a saved copy or a local server.

**One big function.** Fetching, parsing and printing separately are each easy to test and reuse.

## Key points

- Build one source and one destination end to end first.
- Small functions: fetch, parse, show.
- Catch URLError, HTTPError and ParseError per feed, and report which feed failed.
- Develop against a local copy of the feed.
