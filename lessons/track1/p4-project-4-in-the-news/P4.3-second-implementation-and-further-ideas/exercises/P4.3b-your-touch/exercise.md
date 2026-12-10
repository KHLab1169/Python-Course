# Your touch

Keep only headlines containing chosen keywords, and sort items by date.

## Hints

- Filter in one place, in the agent, so every destination gets the same list. Keep an item if any keyword appears in its lowercased title.
- Turn each item's pubDate text into a datetime with email.utils.parsedate_to_datetime. Items without a date can use a very old date so they sort last.
- Sort with items.sort(key=..., reverse=True) to get the newest first.

## Explanation

Overriding collect() in a subclass adds filtering and sorting without touching the original agent, and every destination benefits. Lowercasing both the keywords and the titles makes the match ignore case. Feed dates in different time zones still sort correctly because parsedate_to_datetime keeps the zone information.

## Checklist

- Keep only headlines containing chosen keywords, and sort items by date
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
