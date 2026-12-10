import io
from xml.sax import parse
from xml.sax.handler import ContentHandler


class Printer(ContentHandler):
    def __init__(self):
        super().__init__()
        self.depth = 0

    def startElement(self, name, attrs):
        print("  " * self.depth + f"start {name} {dict(attrs)}")
        self.depth += 1

    def endElement(self, name):
        self.depth -= 1
        print("  " * self.depth + f"end {name}")


xml = b'<menu><dish price="9">Soup</dish><dish price="14">Pasta</dish></menu>'
parse(io.BytesIO(xml), Printer())
