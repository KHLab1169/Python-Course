from html.parser import HTMLParser


class _LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.found = []

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        href = (dict(attrs).get("href") or "").strip()
        if href and not href.startswith("#"):
            self.found.append(href)


def links(html):
    parser = _LinkParser()
    parser.feed(html)
    return parser.found
