# --- news2.py ---
import sys
import xml.etree.ElementTree as ET
from urllib.error import URLError
from urllib.request import Request, urlopen


def headlines(url, count=10):
    """Return up to count titles, or an empty list if anything goes wrong."""
    try:
        request = Request(url, headers={"User-Agent": "beginner-news-reader"})
        with urlopen(request, timeout=10) as response:
            root = ET.fromstring(response.read())
    except (URLError, TimeoutError) as error:
        print(f"Could not reach {url}: {getattr(error, 'reason', error)}")
        return []
    except ET.ParseError as error:
        print(f"{url} is not a valid feed: {error}")
        return []
    return [item.findtext("title") for item in root.iter("item")][:count]


if __name__ == "__main__":
    if "--demo" in sys.argv:
        import demo_server
        base = demo_server.start()
        urls = [base + "city.xml", "http://127.0.0.1:9/down.xml", base + "broken.xml"]
    else:
        urls = sys.argv[1:] or ["https://feeds.bbci.co.uk/news/rss.xml"]
    for url in urls:
        titles = headlines(url)
        print(f"{len(titles)} headlines from {url.rsplit('/', 1)[-1]}")
        for title in titles:
            print("  -", title)
