# Reports and alerts

Write a Markdown or HTML report of changes and send a webhook alert for changes in high-priority folders.

Name the functions `render_report(changes)`, which returns the text of the report, and `send_webhook(url, changes)`, which posts JSON with urllib.request and returns True, or False when it fails. Each change has a path, a kind and attributes.

## Hints

- Build the Markdown report as a list of lines: title, timestamp, a one-line summary, then a table row per change.
- Filter changes by asking the policy for each path's rule and keeping those with priority high.
- Post a short summary to the webhook, cap the list at ten items, and return False instead of raising when it fails.

## Explanation

A Markdown report reads well in a terminal, on GitHub and in an email, with no extra dependencies. Sending only high-priority changes to chat keeps alerts rare enough that people still read them. Returning a boolean from send_webhook lets the caller decide what a failure means. Dumping every change into one chat message is the usual mistake; long lists get truncated or ignored.

## Checklist

- Write a Markdown or HTML report of changes and send a webhook alert for changes in high-priority folders
- Only changes in high-priority folders go to the webhook, at most ten per message
- The report has a one-line summary and a row per change
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
