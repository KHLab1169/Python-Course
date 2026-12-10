import html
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


if __name__ == "__main__":
    parse("website.xml", SiteBuilder("public"))
