# Second implementation and further ideas

Source and destination classes so you can combine any feeds with any outputs.

## Idea

The second implementation turns the plan into classes. A **source** is any object with a method that returns news items: `RSSSource(url)`, `JSONSource(url)`, `FileSource(path)`. A **destination** is any object with a method that receives items: `TerminalDestination()`, `HTMLDestination(path)`. A small **agent** holds a list of each and moves items from all sources to all destinations.

The agent never needs to know what RSS or HTML is. It just calls `get_items()` on each source and `receive_items(items)` on each destination. This is duck typing from chapter 7 put to work: anything with the right method fits, so new sources and destinations plug in without changing the agent.

Further ideas build on this naturally: filtering (only headlines containing a keyword), removing duplicates that several feeds carry, sorting everything by date, or a destination that only writes items newer than the last run. Each can be a small class or a step in the agent.

## How

- Sources: classes with `get_items()` returning a list of NewsItem objects.
- Destinations: classes with `receive_items(items)`.
- Agent: `add_source`, `add_destination`, `distribute()` that collects from every source and sends to every destination.
- Add filtering and de-duplication in the agent (or as wrapper sources).
- Each new format is one new class; nothing else changes.

## Common mistakes

**Letting the agent know about formats.** Then every new format changes the agent. Keep format details inside sources and destinations.

**Comparing raw links for duplicates.** Small differences hide real duplicates. Normalise first.

**Forgetting that one source failing should not stop the rest.** Catch errors per source.

## Key points

- Sources provide items, destinations receive them, and an agent connects them.
- Duck typing lets any object with the right method plug in.
- Filtering, sorting and de-duplication fit naturally in the agent.
- New formats are new classes; existing code stays the same.
