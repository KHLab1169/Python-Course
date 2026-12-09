from html.parser import HTMLParser


class _LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        href = (dict(attrs).get("href") or "").strip()
        if href and not href.startswith("#") and href not in self.found:
            self.found.append(href)


def links(html):
    parser = _LinkParser()
    parser.feed(html)
    return parser.found
