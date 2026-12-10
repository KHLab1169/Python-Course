import xml.etree.ElementTree as ET

def problems(root):
    found = []
    seen = set()
    def check(elem, path):
        for child in elem:
            name = child.get("name")
            if child.tag in ("page", "directory") and not name:
                found.append(f"{path}: a <{child.tag}> has no name")
                continue
            if child.tag == "page":
                full = f"{path}{name}"
                if full in seen:
                    found.append(f"duplicate page {full}")
                seen.add(full)
                if not child.get("title"):
                    found.append(f"{full}: missing title")
            elif child.tag == "directory":
                check(child, f"{path}{name}/")
    check(root, "/")
    return found

xml = '<website><page name="a" title="A"/><page name="a" title="Again"/><directory><page name="b"/></directory></website>'
print(problems(ET.fromstring(xml)) or "no problems")