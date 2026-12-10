import threading
import xml.etree.ElementTree as ET
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.request import urlopen

Path("feed.xml").write_text("""<rss><channel><title>Local News</title>
<item><title>Library opens late on Fridays</title></item>
<item><title>Farmers market moves indoors</title></item>
</channel></rss>""")

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

server = HTTPServer(("127.0.0.1", 0), Quiet)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_address[1]}/feed.xml"

def fetch(url):
    with urlopen(url, timeout=5) as r:
        return r.read().decode("utf-8")

def parse(text):
    root = ET.fromstring(text)
    return root.findtext("channel/title"), [i.findtext("title") for i in root.iter("item")]

def show(name, titles):
    print(f"== {name} ==")
    for t in titles:
        print(" -", t)

show(*parse(fetch(url)))
server.shutdown()