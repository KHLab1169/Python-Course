# Plan the aggregator

How RSS feeds are structured, which feeds to use, and why the program should keep news sources separate from destinations.

## Idea

The fourth project is a **news aggregator**: a program that collects headlines from several **RSS** feeds and puts them together in one place. RSS is an XML format that websites publish so programs can follow their latest items. A feed has a `<channel>` with a title and a list of `<item>` elements, each with a title, a link, a description and a publication date.

The planning insight is to keep **sources** (where news comes from: an RSS feed, a JSON API, a local file) separate from **destinations** (where it goes: the terminal, an HTML page, an email). If the core program only moves "news items" from sources to destinations, you can combine any source with any destination, and adding a new one never touches the rest.

Dates need care. RSS uses the email date format (`Fri, 30 Oct 2026 14:00:00 GMT`), which `email.utils.parsedate_to_datetime` reads into a proper `datetime`. With real dates you can sort items from all feeds into one timeline.

## How

- RSS structure: `rss/channel/title`, then `channel/item` elements with `title`, `link`, `description`, `pubDate`.
- ElementTree's `findtext("channel/title")` and `findall("channel/item")` read it.
- Parse dates with `email.utils.parsedate_to_datetime`.
- Represent each headline as a small object (a dataclass) with the same fields, whatever the source.
- Plan source classes and destination classes that share a common item type.

## Common mistakes

**Mixing fetching, parsing and printing in one function.** Keep sources, items and destinations separate.

**Sorting dates as strings.** "Fri, 30 Oct" versus "Mon, 02 Nov" sorts wrongly. Parse them first.

**Assuming every feed has every field.** Use `findtext(path, default="")`.

## Key points

- RSS is XML: a channel with items that have a title, link and date.
- Separate sources from destinations, connected by one item type.
- Parse RSS dates with `email.utils.parsedate_to_datetime`.
- A dataclass gives every item the same, readable shape.
