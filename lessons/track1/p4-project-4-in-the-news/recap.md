# Recap: Project 4: In the news

## Summary

- RSS feeds are XML files with a channel of items, each with a title, a link and a date.
- Download with urllib, parse with ElementTree, and handle unreachable sites and broken XML separately.
- Small classes give every headline the same shape whatever its source.
- Sources and destinations connected by an agent let you mix any inputs with any outputs.
- Filtering and sorting in a subclass extend the program without changing working code.

## Functions

| Call | What it does |
| --- | --- |
| urllib.request.Request(url, headers=...) | A request with extra headers such as User-Agent. |
| ET.fromstring(bytes) | Parse downloaded XML directly. |
| element.findtext(path) | Text of a child element, or None. |
| email.utils.parsedate_to_datetime(text) | Read an RSS or email date. |
| ET.ParseError / urllib.error.URLError | The errors a feed reader must handle. |
| list.sort(key=..., reverse=True) | Sort items by any value, largest first. |
| any(iterable) | True when at least one item is true. |

## Next

Project 5 makes the network two-way: a chat server where several people talk to each other in real time.

## Explore further

- Read the feed list from a text file so you can add feeds without editing code.
- Remember which headlines you have already seen and mark new ones.
- Add an EmailDestination that sends you the morning headlines.
- Support Atom feeds, which use <entry> instead of <item>.
