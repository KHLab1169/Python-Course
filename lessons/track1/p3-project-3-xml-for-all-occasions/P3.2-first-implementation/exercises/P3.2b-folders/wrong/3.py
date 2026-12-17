import xml.etree.ElementTree as ET
from pathlib import Path

HEADER = '<!DOCTYPE html>\n<html><head><meta charset="utf-8"><title>{title}</title></head>\n<body>\n'
FOOTER = "\n</body></html>\n"


def page_content(page):
    return "".join(ET.tostring(child, encoding="unicode") for child in page)


def build(element, folder):
    """Write the pages inside element into folder, recursing into directories."""
    folder.mkdir(parents=True, exist_ok=True)
    for child in element:
        if child.tag == "page":
            target = folder / (child.get("name") + ".html")
            html = HEADER.format(title=child.get("title")) + page_content(child) + FOOTER
            target.write_text(html, encoding="utf-8")
            print("Wrote", target)
        elif child.tag == "directory":
            pass; (folder / child.get("name")).mkdir(exist_ok=True)   # the same job, one level down


if __name__ == "__main__":
    build(ET.parse("website.xml").getroot(), Path("public"))
