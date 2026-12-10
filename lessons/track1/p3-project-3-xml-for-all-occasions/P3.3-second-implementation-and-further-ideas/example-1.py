import io
from xml.sax import parse
from xml.sax.handler import ContentHandler
from xml.sax.saxutils import escape

class SiteBuilder(ContentHandler):
    def __init__(self):
        super().__init__()
        self.folders, self.files, self.current = [], {}, None

    def startElement(self, name, attrs):
        method = getattr(self, "start_" + name, None)
        if method:
            method(attrs)
        elif self.current is not None:
            self.files[self.current].append(f"<{name}>")

    def endElement(self, name):
        method = getattr(self, "end_" + name, None)
        if method:
            method()
        elif self.current is not None:
            self.files[self.current].append(f"</{name}>")

    def characters(self, text):
        if self.current is not None and text.strip():
            self.files[self.current].append(escape(text))

    def start_directory(self, attrs): self.folders.append(attrs["name"])
    def end_directory(self): self.folders.pop()
    def start_page(self, attrs):
        self.current = "/".join(self.folders + [attrs["name"] + ".html"])
        self.files[self.current] = []
    def end_page(self): self.current = None

xml = b"""<website><page name="index"><h1>Home</h1></page>
<directory name="recipes"><page name="tea"><p>Tea &amp; biscuits</p></page></directory></website>"""
builder = SiteBuilder()
parse(io.BytesIO(xml), builder)
for path, parts in builder.files.items():
    print(path, "->", "".join(parts))