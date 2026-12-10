import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

rss = """<rss version="2.0"><channel>
  <title>Tea Times</title>
  <item><title>New green tea arrives</title><link>https://example.com/green</link>
        <pubDate>Fri, 30 Oct 2026 14:00:00 GMT</pubDate></item>
  <item><title>Scone recipe contest</title><link>https://example.com/scones</link>
        <pubDate>Mon, 02 Nov 2026 09:30:00 GMT</pubDate></item>
</channel></rss>"""

root = ET.fromstring(rss)
print("Feed:", root.findtext("channel/title"))
for item in root.findall("channel/item"):
    when = parsedate_to_datetime(item.findtext("pubDate"))
    print(f"{when:%d %b %H:%M}  {item.findtext('title')}  <{item.findtext('link')}>")