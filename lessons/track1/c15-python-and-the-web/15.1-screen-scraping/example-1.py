from html.parser import HTMLParser

page = """
<html><body>
  <h1>Python resources</h1>
  <p>Start with the <a href="https://docs.python.org/3/tutorial/">official tutorial</a>,
     then try <a href="https://realpython.com" class="ext">Real Python</a>.</p>
  <a name="top">Back to top</a>
</body></html>
"""

class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self._href = None

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")

    def handle_data(self, data):
        if self._href and data.strip():
            self.links.append((data.strip(), self._href))

    def handle_endtag(self, tag):
        if tag == "a":
            self._href = None

parser = LinkCollector()
parser.feed(page)
for text, url in parser.links:
    print(f"{text}: {url}")