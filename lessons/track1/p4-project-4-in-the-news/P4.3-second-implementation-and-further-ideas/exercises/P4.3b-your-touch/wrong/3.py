# --- news_filtered.py ---
import sys
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from news_agent import (HTMLDestination, NewsAgent, PlainDestination,
                        RSSSource)

OLDEST = datetime.min.replace(tzinfo=timezone.utc)


def when(item):
    """The item's date as a datetime, or OLDEST if it has none."""
    try:
        return parsedate_to_datetime(item.date)
    except (TypeError, ValueError):
        return OLDEST


class FilteredNewsAgent(NewsAgent):
    def __init__(self, keywords):
        super().__init__()
        self.keywords = [k.lower() for k in keywords]

    def collect(self):
        items = super().collect()
        if self.keywords:
            items = [i for i in items
                     if any(k in i.title.lower() for k in self.keywords)]
        items.sort(key=lambda i: i.date or "", reverse=True)       # newest first
        return items


if __name__ == "__main__":
    agent = FilteredNewsAgent(["python", "montreal"])
    if "--demo" in sys.argv:
        import demo_server
        base = demo_server.start()
        agent.add_source(RSSSource(base + "city.xml", "City"))
        agent.add_source(RSSSource(base + "tech.xml", "Tech"))
    else:
        agent.add_source(RSSSource("https://feeds.bbci.co.uk/news/rss.xml", "BBC"))
    agent.add_destination(PlainDestination())
    agent.add_destination(HTMLDestination("my_news.html"))
    agent.distribute()
