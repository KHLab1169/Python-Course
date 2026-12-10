# Reports and alerts

Write a Markdown or HTML report of changes and send a webhook alert for changes in high-priority folders.

## Hints

- Build the Markdown report as a list of lines: title, timestamp, a one-line summary, then a table row per change.
- Filter changes by asking the policy for each path's rule and keeping those with priority high.
- Post a short summary to the webhook, cap the list at ten items, and return False instead of raising when it fails.

## Explanation

A Markdown report reads well in a terminal, on GitHub and in an email, with no extra dependencies. Sending only high-priority changes to chat keeps alerts rare enough that people still read them. Returning a boolean from send_webhook lets the caller decide what a failure means. Dumping every change into one chat message is the usual mistake; long lists get truncated or ignored.

## Checklist

- Write a Markdown or HTML report of changes and send a webhook alert for changes in high-priority folders
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
