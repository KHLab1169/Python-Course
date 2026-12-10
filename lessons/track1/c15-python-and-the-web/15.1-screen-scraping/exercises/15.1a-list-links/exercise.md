# List links

Use html.parser to print every link (href) in a page of HTML.

## Hints

- Subclass html.parser.HTMLParser and override handle_starttag(self, tag, attrs).
- attrs is a list of (name, value) pairs. dict(attrs) turns it into a dictionary you can call get('href') on.
- Collect the links in a list attribute, call feed() with the HTML, then print the list.

## Explanation

The parser calls handle_starttag for every opening tag, and the method keeps only <a> tags that really have an href. A common mistake is assuming every <a> has an href and getting None in the list. Run it with a URL on the command line to try a real page.
