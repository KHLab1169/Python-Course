import xml.etree.ElementTree as ET
from pathlib import Path

xml = """<website>
  <page name="index" title="Home"><h1>Welcome</h1><p>Recipes inside.</p></page>
  <directory name="recipes">
    <page name="tea" title="Perfect tea"><h1>Tea</h1><p>Steep 4 minutes.</p></page>
  </directory>
</website>"""

TEMPLATE = "<html><head><title>{title}</title></head><body>\n{body}\n</body></html>\n"

def build(elem, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for child in elem:
        if child.tag == "directory":
            build(child, folder / child.get("name"))
        elif child.tag == "page":
            body = "".join(ET.tostring(part, encoding="unicode") for part in child)
            (folder / f"{child.get('name')}.html").write_text(TEMPLATE.format(title=child.get("title"), body=body))

build(ET.fromstring(xml), Path("site"))
for path in sorted(Path("site").rglob("*.html")):
    print(path)
print(Path("site/recipes/tea.html").read_text())