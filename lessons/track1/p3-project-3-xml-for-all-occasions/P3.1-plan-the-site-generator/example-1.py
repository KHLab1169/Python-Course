import xml.etree.ElementTree as ET

xml = """<website>
  <page name="index" title="Home"><h1>Welcome</h1></page>
  <directory name="recipes">
    <page name="tea" title="Perfect tea"><p>Boil, steep 4 minutes.</p></page>
    <page name="scones" title="Scones"><p>Flour, butter, milk.</p></page>
  </directory>
</website>"""

root = ET.fromstring(xml)

def walk(elem, path=""):
    for child in elem:
        if child.tag == "directory":
            walk(child, path + child.get("name") + "/")
        elif child.tag == "page":
            print(f"{path}{child.get('name')}.html  ({child.get('title')})")

walk(root)
print([p.get("name") for p in root.iter("page")])