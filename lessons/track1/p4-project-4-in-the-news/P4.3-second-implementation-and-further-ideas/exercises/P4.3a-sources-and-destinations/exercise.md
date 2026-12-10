# Sources and destinations

Write an RSSSource class, two destinations (PlainDestination and HTMLDestination) and a NewsAgent that connects them.

## Hints

- A source has one job: get_items() returns a list of NewsItem objects. A destination has one job: receive_items(items) does something with them.
- NewsAgent keeps two lists. add_source and add_destination append to them; distribute() gathers items from every source, then hands the full list to every destination.
- In HTMLDestination, escape titles and links with html.escape before writing them into the page, and write the file with encoding='utf-8'.

## Explanation

The agent does not know what RSS is or what HTML is; it just moves items from sources to destinations. To add a new kind of source (a JSON API, say) you write one class with get_items and nothing else changes. Escaping matters because headlines can contain & or < characters that would otherwise break the page.

## Checklist

- Write an RSSSource class, two destinations (PlainDestination and HTMLDestination) and a NewsAgent that connects them
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
