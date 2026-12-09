from html.parser import HTMLParser


class _LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = (dict(attrs).get("href") or "").strip()
        if href and not href.startswith("#") and href not in self.found:
            self.found.append(href)


def links(html):
    """The distinct link targets in html, in order."""
    parser = _LinkParser()
    parser.feed(html)
    parser.close()
    return parser.found
