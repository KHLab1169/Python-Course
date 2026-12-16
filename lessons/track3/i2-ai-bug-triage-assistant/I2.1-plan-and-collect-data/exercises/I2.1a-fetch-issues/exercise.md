# Fetch issues

Write a script that downloads closed issues with labels from a public GitHub repository, with paging and a saved sample for offline work.

Do the downloading in `fetch_issues(repo, client, max_pages=10)`, where client is an httpx.Client. It returns the issues as GitHub sent them, without the pull requests.

## Hints

- Use httpx.Client with the Accept: application/vnd.github+json header, and an Authorization header only when a GITHUB_TOKEN environment variable is set.
- Loop while there is a next URL: request it, keep items that have no "pull_request" key, then read the next URL from the Link header. Stop at a page limit as well.
- For offline work, keep a small hand-written sample of issues in the same shape GitHub returns, and test the paging logic with httpx.MockTransport so no test touches the network.

## Explanation

Paging follows the server's Link header rather than guessing page numbers, and pull requests are dropped because GitHub returns them from the issues endpoint too. httpx.MockTransport lets the tests check paging and filtering without a network or a token. A common mistake is passing the original params again with the next URL, which duplicates the query string; that is why params is set to None after the first request.

## Checklist

- Write a script that downloads closed issues with labels from a public GitHub repository, with paging and a saved sample for offline work
- Paging follows the Link header, and pull requests are left out
- With no network it reads the saved sample, and the token comes only from the environment
- pytest passes on a fresh clone
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
