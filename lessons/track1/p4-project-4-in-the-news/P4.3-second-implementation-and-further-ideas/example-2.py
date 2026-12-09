from dataclasses import dataclass

@dataclass
class Item:
    title: str
    link: str
    source: str

def unique(items):
    seen = set()
    for item in items:
        key = item.link.rstrip("/").lower()
        if key not in seen:
            seen.add(key)
            yield item

items = [
    Item("Green tea arrives", "https://example.com/green", "Tea Times"),
    Item("Green tea is here!", "https://EXAMPLE.com/green/", "Daily Brew"),
    Item("Scone contest", "https://example.com/scones", "Tea Times"),
]
for item in unique(items):
    print(item.source, "-", item.title)