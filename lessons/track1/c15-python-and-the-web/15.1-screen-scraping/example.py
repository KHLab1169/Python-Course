from html.parser import HTMLParser

class HeadingPrinter(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_heading = False              # are we inside <h1> or <h2> right now?

    def handle_starttag(self, tag, attrs):   # called for every opening tag
        if tag in ("h1", "h2"):
            self.in_heading = True

    def handle_endtag(self, tag):            # called for every closing tag
        if tag in ("h1", "h2"):
            self.in_heading = False

    def handle_data(self, data):             # called for the text between tags
        if self.in_heading:
            print("Heading:", data.strip())

page = """<html><body>
<h1>Tea Shop</h1><p>Welcome!</p>
<h2>Green teas</h2><p>Sencha, matcha</p>
<h2>Black teas</h2><p>Assam, Darjeeling</p>
</body></html>"""

HeadingPrinter().feed(page)
