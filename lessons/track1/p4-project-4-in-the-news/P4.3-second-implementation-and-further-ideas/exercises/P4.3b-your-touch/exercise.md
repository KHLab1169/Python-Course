# Your touch

Keep only headlines containing chosen keywords, and sort items by date.

Save your P4.3a program as `news_agent.py` and write a class `FilteredNewsAgent(keywords)` based on its `NewsAgent`. The checks use the model answer of P4.3a, where an item's date text is in `item.date` and is `None` if the feed has none.

## Hints

- Filter in one place, in the agent, so every destination gets the same list. Keep an item if any keyword appears in its lowercased title.
- Turn each item's pubDate text into a datetime with email.utils.parsedate_to_datetime. Items without a date can use a very old date so they sort last.
- Sort with items.sort(key=..., reverse=True) to get the newest first.

## Explanation

Overriding collect() in a subclass adds filtering and sorting without touching the original agent, and every destination benefits. Lowercasing both the keywords and the titles makes the match ignore case. Feed dates in different time zones still sort correctly because parsedate_to_datetime keeps the zone information.

## Checklist

- Keep only headlines containing chosen keywords, and sort items by date
- Keywords match regardless of capitals, and the filter is in one place so every destination gets the same list
- Items are newest first, and items without a date come last instead of crashing the sort
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
