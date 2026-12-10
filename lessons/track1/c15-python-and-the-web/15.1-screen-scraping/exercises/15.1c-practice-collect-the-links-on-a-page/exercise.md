# Practice: Collect the links on a page

Write a small scraper with html.parser: given the HTML of a page, collect where its links point.

Specification: links(html) returns the href values of all <a> tags, in the order they appear, each only once.
- Skip <a> tags with no href, an empty href, or an href that starts with # (a link within the page).
- Strip spaces around each href.
- Use a subclass of html.parser.HTMLParser, not regular expressions.

Example: links('<a href="/a">A</a> <a href="#top">top</a> <a href=" /b ">B</a> <a href="/a">again</a>') returns ["/a", "/b"].

## Hints

- Subclass HTMLParser, call super().__init__() in your __init__, and keep a list of what you found.
- handle_starttag(self, tag, attrs) is called for every opening tag; tag is lower-cased for you and attrs is a list of (name, value) pairs, so dict(attrs).get('href') reads the link.
- In links(), make a parser, feed(html), and return its list.

## Explanation

HTMLParser deals with what real pages contain and regular expressions miss: upper-case tags, unquoted or single-quoted attributes, attributes in any order, and entities such as &amp; (decoded for you). It also hands you the tag name, so a <link> stylesheet is not mistaken for a link. For bigger jobs Beautiful Soup or lxml give you a searchable tree, but they rest on the same idea: parse first, then ask questions.
