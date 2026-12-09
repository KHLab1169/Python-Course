# --- news_agent.py ---
import html
import sys
import xml.etree.ElementTree as ET
from urllib.error import URLError
from urllib.request import Request, urlopen


class NewsItem:
    def __init__(self, title, link, source, date=None):
        self.title, self.link, self.source, self.date = title, link, source, date

    def __str__(self):
        return f"[{self.source}] {self.title}"


class RSSSource:
    """Knows how to get NewsItems from one RSS feed."""

    def __init__(self, url, name):
        self.url, self.name = url, name

    def get_items(self):
        try:
            request = Request(self.url, headers={"User-Agent": "news-agent"})
            with urlopen(request, timeout=10) as response:
                root = ET.fromstring(response.read())
        except (URLError, TimeoutError, ET.ParseError) as error:
            print(f"Skipping {self.name}: {error}", file=sys.stderr)
            return []
        return [NewsItem(i.findtext("title"), i.findtext("link"), self.name,
                         i.findtext("pubDate"))
                for i in root.iter("item")]


class PlainDestination:
    """Prints headlines in the terminal."""

    def receive_items(self, items):
        for item in items:
            print(item)


class HTMLDestination:
    """Writes headlines to an HTML file."""

    def __init__(self, filename):
        self.filename = filename

    def receive_items(self, items):
        rows = [f'<li><a href="{html.escape(i.link or "#")}">{html.escape(i.title)}</a>'
                f" <small>{html.escape(i.source)}</small></li>" for i in items]
        page = ("<!DOCTYPE html><html><head><meta charset='utf-8'><title>Today's news</title>"
                "</head><body><h1>Today's news</h1><ul>\n" + "\n".join(rows) + "\n</ul></body></html>")
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write(page)
        print(f"Wrote {len(items)} headlines to {self.filename}")


class NewsAgent:
    """Collects items from every source and gives them to every destination."""

    def __init__(self):
        self.sources, self.destinations = [], []

    def add_source(self, source):
        self.sources.append(source)

    def add_destination(self, destination):
        self.destinations.append(destination)

    def collect(self):
        items = []
        for source in self.sources:
            items.extend(source.get_items())
        return items

    def distribute(self):
        items = self.collect()
        for destination in self.destinations:
            destination.receive_items(items)


if __name__ == "__main__":
    agent = NewsAgent()
    if "--demo" in sys.argv:
        import demo_server
        base = demo_server.start()
        agent.add_source(RSSSource(base + "city.xml", "City"))
        agent.add_source(RSSSource(base + "tech.xml", "Tech"))
    else:
        agent.add_source(RSSSource("https://feeds.bbci.co.uk/news/rss.xml", "BBC"))
        agent.add_source(RSSSource("https://blog.python.org/feeds/posts/default?alt=rss", "Python Insider"))
    agent.add_destination(PlainDestination())
    agent.add_destination(HTMLDestination("news.html"))
    agent.distribute()
