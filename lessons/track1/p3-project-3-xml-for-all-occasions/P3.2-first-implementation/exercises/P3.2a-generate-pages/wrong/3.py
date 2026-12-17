import xml.etree.ElementTree as ET
from pathlib import Path

HEADER = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>{title}</title></head>
<body>
"""
FOOTER = """
<footer>Generated from website.xml</footer>
</body></html>
"""


def page_content(page):
    """The HTML inside a <page> element, as text."""
    return "".join(ET.tostring(child, encoding="unicode") for child in page[:1])


root = ET.parse("website.xml").getroot()
out = Path("public")
out.mkdir(exist_ok=True)

for page in root.iter("page"):
    html = HEADER.format(title=page.get("title")) + page_content(page) + FOOTER
    target = out / (page.get("name") + ".html")
    target.write_text(html, encoding="utf-8")
    print("Wrote", target)
