import xml.etree.ElementTree as ET

def parse(text):
    return [i.findtext("title") for i in ET.fromstring(text).iter("item")]

feeds = {
    "Good feed": "<rss><channel><item><title>All fine</title></item></channel></rss>",
    "Broken XML": "<rss><channel><item><title>oops</channel>",
    "Empty feed": "<rss><channel></channel></rss>",
}
for name, text in feeds.items():
    try:
        titles = parse(text)
    except ET.ParseError as error:
        print(f"{name}: could not read the feed ({error})")
        continue
    print(f"{name}: {titles or 'no items'}")