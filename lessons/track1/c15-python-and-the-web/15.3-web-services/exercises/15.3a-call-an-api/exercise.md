# Call an API

Fetch a list of posts from a public JSON API and print the first five titles.

## Hints

- requests.get(url, timeout=10) fetches the page; response.json() gives you the data as Python lists and dictionaries.
- Call response.raise_for_status() so a 404 or 500 answer becomes an exception instead of bad data.
- The posts come back as a list: slice the first five and print each one's 'title' key. Catch requests.RequestException for network problems.

## Explanation

raise_for_status() and the except clause together cover both kinds of failure: a server that answers with an error, and no answer at all. Forgetting timeout= is a common mistake; without it a stuck server can make your program wait forever.
