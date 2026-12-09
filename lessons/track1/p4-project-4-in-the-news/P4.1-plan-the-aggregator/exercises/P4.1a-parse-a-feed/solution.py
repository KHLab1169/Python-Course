import xml.etree.ElementTree as ET

SAMPLE = """<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0"><channel><title>Montreal Tech Weekly</title>
<item><title>Python 3.15 beta lands with faster startup</title><link>https://example.com/a</link><pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item>
<item><title>Local meetup hits 500 members</title><link>https://example.com/b</link><pubDate>Thu, 29 Oct 2026 18:30:00 GMT</pubDate></item>
<item><title>How the metro schedule app was rebuilt</title><link>https://example.com/c</link><pubDate>Tue, 27 Oct 2026 09:15:00 GMT</pubDate></item>
</channel></rss>
"""

# Save a sample feed so this runs on its own. With a real feed you would
# download the file first (see P4.2).
with open("feed.xml", "w", encoding="utf-8") as f:
    f.write(SAMPLE)

root = ET.parse("feed.xml").getroot()
print("Feed:", root.findtext("channel/title"))
for item in root.iter("item"):
    print("-", item.findtext("title"))
    print("  ", item.findtext("link"))
