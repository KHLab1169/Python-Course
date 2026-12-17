import xml.etree.ElementTree as ET

tree = ET.parse("website.xml")
root = tree.getroot()

print("Site:", root.get("title"))
for page in root.iter("page"):          # finds pages at every level
    print(f"{page.get('name'):10} {page.attrib['title']}")
