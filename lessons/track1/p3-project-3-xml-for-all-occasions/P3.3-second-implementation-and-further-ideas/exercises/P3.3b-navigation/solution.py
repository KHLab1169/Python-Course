import xml.etree.ElementTree as ET
import html
import os
from pathlib import Path
from xml.sax import parse
from xml.sax.handler import ContentHandler


class Dispatcher(ContentHandler):
    """Calls start_<tag> and end_<tag> methods when they exist,
    and default_start / default_end otherwise."""

    def startElement(self, name, attrs):
        method = getattr(self, "start_" + name, None)
        if method:
            method(attrs)
        else:
            self.default_start(name, attrs)

    def endElement(self, name):
        method = getattr(self, "end_" + name, None)
        if method:
            method()
        else:
            self.default_end(name)

    def default_start(self, name, attrs):
        pass

    def default_end(self, name):
        pass


class SiteBuilder(Dispatcher):
    def __init__(self, out="public"):
        super().__init__()
        self.folders = [Path(out)]       # a stack: the folder we are in now is last
        self.out = None                  # the page file being written, if any

    # --- structure ---
    def start_website(self, attrs):
        self.folders[-1].mkdir(parents=True, exist_ok=True)

    def start_directory(self, attrs):
        folder = self.folders[-1] / attrs["name"]
        folder.mkdir(parents=True, exist_ok=True)
        self.folders.append(folder)

    def end_directory(self):
        self.folders.pop()

    def start_page(self, attrs):
        path = self.folders[-1] / (attrs["name"] + ".html")
        self.out = open(path, "w", encoding="utf-8")
        self.out.write(self.header(attrs["title"], path))
        print("Writing", path)

    def end_page(self):
        self.out.write("\n</body></html>\n")
        self.out.close()
        self.out = None

    def header(self, title, path):
        return (f"<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">"
                f"<title>{html.escape(title)}</title></head>\n<body>\n")

    # --- page content: copy any other tag straight through ---
    def default_start(self, name, attrs):
        if self.out:
            extra = "".join(f' {k}="{html.escape(v)}"' for k, v in attrs.items())
            self.out.write(f"<{name}{extra}>")

    def default_end(self, name):
        if self.out:
            self.out.write(f"</{name}>")

    def characters(self, text):
        if self.out:
            self.out.write(html.escape(text))



def collect_pages(element, folder):
    """First pass: a list of (path, title) for every page."""
    pages = []
    for child in element:
        if child.tag == "page":
            pages.append((folder / (child.get("name") + ".html"), child.get("title")))
        elif child.tag == "directory":
            pages += collect_pages(child, folder / child.get("name"))
    return pages


class NavSiteBuilder(SiteBuilder):
    def __init__(self, out, pages):
        super().__init__(out)
        self.pages = pages

    def header(self, title, path):
        links = []
        for target, label in self.pages:
            href = os.path.relpath(target, start=path.parent)
            links.append(f'<a href="{href}">{html.escape(label)}</a>')
        nav = "<nav>" + " | ".join(links) + "</nav>\n"
        return super().header(title, path) + nav


if __name__ == "__main__":
    out = Path("public")
    pages = collect_pages(ET.parse("website.xml").getroot(), out)
    parse("website.xml", NavSiteBuilder(out, pages))
    print(pages[-1][0].read_text(encoding="utf-8"))       # the last page, menu included
