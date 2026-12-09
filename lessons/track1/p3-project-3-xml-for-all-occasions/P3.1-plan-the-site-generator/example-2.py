import io
from xml.sax import parse
from xml.sax.handler import ContentHandler

class Outline(ContentHandler):
    def __init__(self):
        super().__init__()
        self.depth = 0

    def startElement(self, name, attrs):
        if name in ("directory", "page"):
            print("  " * self.depth + f"{name}: {attrs.get('name')}")
            self.depth += 1

    def endElement(self, name):
        if name in ("directory", "page"):
            self.depth -= 1

xml = b"""<website><page name="index"/><directory name="recipes"><page name="tea"/>
<directory name="baking"><page name="scones"/></directory></directory></website>"""
parse(io.BytesIO(xml), Outline())