# Print every link (href) found in a page of HTML.
import sys
from html.parser import HTMLParser
from urllib.request import urlopen

class LinkLister(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []                         # collected href values

    def handle_starttag(self, tag, attrs):
        if tag == "a":                          # only <a> tags are links
            href = dict(attrs).get("href")      # attrs is a list of (name, value) pairs
            if href:                            # some <a> tags have no href
                self.links.append(href)

SAMPLE = """
<html><body>
  <p>Read the <a href="https://docs.python.org/3/">documentation</a>.</p>
  <p>Back to the <a href="/index.html">home page</a> or the
     <a class="small" href="contact.html">contact page</a>.</p>
  <a name="bottom">This anchor has no href</a>
</body></html>
"""

if len(sys.argv) > 1:                           # a URL was given: fetch the real page
    with urlopen(sys.argv[1]) as response:
        html = response.read().decode("utf-8", errors="replace")
else:                                           # otherwise use the sample above
    html = SAMPLE

parser = LinkLister()
parser.feed(html)
for number, link in enumerate(parser.links, start=1):
    print(number, link)
