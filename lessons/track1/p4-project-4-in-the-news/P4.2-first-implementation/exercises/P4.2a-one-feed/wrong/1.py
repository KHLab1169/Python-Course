# --- news1.py ---
import sys
import xml.etree.ElementTree as ET
from urllib.request import Request, urlopen

FEED_URL = "https://feeds.bbci.co.uk/news/rss.xml"


def get_headlines(url, count=10):
    request = Request(url, headers={"User-Agent": "beginner-news-reader"})
    with urlopen(request, timeout=10) as response:
        root = ET.fromstring(response.read())
    return [item.findtext("title") for item in root.iter("item")][:count]


if __name__ == "__main__":
    url = FEED_URL
    if "--demo" in sys.argv:              # use the local sample server instead
        import demo_server
        url = demo_server.start() + "tech.xml"
    for number, title in enumerate(get_headlines(url), start=1):
        print(f"{number:2}. {title}")

# --- demo_server.py ---
"""A tiny local web server with sample feeds, so the news programs can be
tried without the internet. Not needed when you use real feed URLs."""
import threading
from functools import partial      # partial(f, x=1) is f with x=1 already filled in
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):     # do not print a line for every request
        pass


def item(title, day, hour):
    return (f"<item><title>{title}</title><link>https://example.com/{day}-{hour}</link>"
            f"<pubDate>{day} Oct 2026 {hour:02d}:00:00 GMT</pubDate></item>")


def write_samples(folder):
    folder = Path(folder)
    folder.mkdir(exist_ok=True)
    tech = [item(f"Tech story {n}: Python tip number {n}", 10 + n, 9) for n in range(11, -1, -1)]
    city = [item("Snow expected in Montreal this weekend", 30, 7),
            item("New bike lanes open downtown", 28, 12),
            item("Python workshop at the public library", 26, 15)]
    for name, title, items in [("tech.xml", "Tech", tech), ("city.xml", "City", city)]:
        (folder / name).write_text('<?xml version="1.0"?><rss version="2.0"><channel>'
                                   f"<title>{title}</title>" + "".join(items) + "</channel></rss>")
    (folder / "broken.xml").write_text("<rss><channel><title>Oops")


def start(folder="feeds"):
    """Serve folder on a free port. Returns the base URL."""
    write_samples(folder)
    handler = partial(QuietHandler, directory=folder)
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_address[1]}/"
