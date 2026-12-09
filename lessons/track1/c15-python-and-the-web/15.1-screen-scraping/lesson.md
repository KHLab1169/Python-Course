# Screen scraping

Reading HTML with html.parser, and when to reach for a library like Beautiful Soup instead.

## Idea

**Screen scraping** means pulling information out of web pages that were written for people, not programs. A page is HTML: text marked up with **tags** like `<h1>`, `<a href="...">` and `<td>`, nested inside each other. To extract data you read the HTML, find the tags you care about and collect their text or attributes.

Python's built-in `html.parser` module reads HTML as a stream of events. You subclass `HTMLParser` and override methods: `handle_starttag(tag, attrs)` is called for each opening tag, `handle_endtag(tag)` for each closing one, and `handle_data(data)` for the text in between. Your class keeps whatever state it needs, such as "am I inside a heading right now?". This needs nothing installed, and it is a good way to understand how HTML is structured.

For real projects most people use **Beautiful Soup** (`pip install beautifulsoup4`), which builds a tree you can search: `soup.find_all("a")`, `soup.select("table.prices td")`. It copes well with the messy HTML found on real sites. Whichever you use, check a site's terms of use and `robots.txt`, keep requests slow and few, and prefer an official API (lesson 15.3) when one exists.

## How

- Subclass `HTMLParser`; call `super().__init__()` in `__init__`; feed text with `parser.feed(html)`.
- `handle_starttag(self, tag, attrs)`: `attrs` is a list of `(name, value)` pairs; `dict(attrs)` makes it easy to read.
- `handle_data(self, data)`: text between tags; track where you are with flags.
- `handle_endtag(self, tag)`: reset flags when an element closes.
- Beautiful Soup: `BeautifulSoup(html, "html.parser")`, then `find`, `find_all`, `select`, `.get_text()`, `["href"]`.
- Scrape politely: respect robots.txt and terms, add delays, use an API when available.

## Common mistakes

**Parsing HTML with plain string methods or regular expressions.** Attributes can be in any order and tags nested in surprising ways. Use a parser.

**Forgetting `super().__init__()` in an HTMLParser subclass.** The parser is not set up and `feed` fails.

**Assuming the page never changes.** A site redesign breaks scrapers. Check for missing elements instead of crashing.

**Scraping when an API exists.** APIs are stable, documented and allowed; scraping may not be.

## Key points

- Scraping extracts data from HTML meant for people.
- `HTMLParser` calls your methods for start tags, end tags and text; track state with attributes.
- Beautiful Soup builds a searchable tree with `find_all` and CSS `select`.
- Scrape politely and prefer official APIs.
