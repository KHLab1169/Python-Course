from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class NewsItem:
    title: str
    link: str
    published: datetime
    source: str

items = [
    NewsItem("Scone recipe contest", "https://example.com/scones", datetime(2026, 11, 2, 9, 30, tzinfo=timezone.utc), "Tea Times"),
    NewsItem("Kettle prices fall", "https://example.org/kettles", datetime(2026, 11, 1, 18, 0, tzinfo=timezone.utc), "Kitchen News"),
    NewsItem("New green tea arrives", "https://example.com/green", datetime(2026, 10, 30, 14, 0, tzinfo=timezone.utc), "Tea Times"),
]
for item in sorted(items, key=lambda i: i.published, reverse=True):
    print(f"{item.published:%d %b}  [{item.source}] {item.title}")