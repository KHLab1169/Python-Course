"""Instant markup, second version: rules decide what a block is,
handlers decide how it is written."""
import html
import re
import sys


# ---------- handlers: how to write things ----------

class Handler:
    """Base class. Subclasses define start_<kind>, end_<kind> and sub_<kind>."""

    def start(self, kind):
        getattr(self, "start_" + kind, lambda: None)()

    def end(self, kind):
        getattr(self, "end_" + kind, lambda: None)()

    def sub(self, kind):
        """Return a function usable as the replacement in re.sub."""
        method = getattr(self, "sub_" + kind, None)
        return method or (lambda match: match.group(0))

    def escape(self, text):
        """Make plain text safe for this format. Most formats need nothing."""
        return text

    def feed(self, text):
        print(text)


class HTMLHandler(Handler):
    def escape(self, text):
        return html.escape(text)

    def start_document(self): print("<html><body>")
    def end_document(self): print("</body></html>")
    def start_title(self): print("<h1>", end="")
    def end_title(self): print("</h1>")
    def start_heading(self): print("<h2>", end="")
    def end_heading(self): print("</h2>")
    def start_list(self): print("<ul>")
    def end_list(self): print("</ul>")
    def start_listitem(self): print("  <li>", end="")
    def end_listitem(self): print("</li>")
    def start_paragraph(self): print("<p>", end="")
    def end_paragraph(self): print("</p>")
    def sub_emphasis(self, match): return f"<em>{match.group(1)}</em>"

    def feed(self, text):
        print(text, end="")


# ---------- rules: what kind of block is this? ----------

class Rule:
    kind = "paragraph"

    def matches(self, block, parser):
        return True

    def apply(self, block, handler):
        handler.start(self.kind)
        handler.feed(block)
        handler.end(self.kind)
        return True          # True means: stop trying other rules


class ListItemRule(Rule):
    kind = "listitem"

    def matches(self, block, parser):
        return block.startswith("- ")

    def apply(self, block, handler):
        return super().apply(block[2:], handler)


class ListRule(Rule):
    """Opens a list before the first item and closes it after the last one."""
    kind = "list"

    def __init__(self):
        self.inside = False

    def matches(self, block, parser):
        return True          # it must see every block to know when a list ends

    def apply(self, block, handler):
        if not self.inside and block.startswith("- "):
            handler.start("list")
            self.inside = True
        elif self.inside and not block.startswith("- "):
            handler.end("list")
            self.inside = False
        return False         # never stops the other rules


class TitleRule(Rule):
    kind = "title"

    def matches(self, block, parser):
        return parser.first and "\n" not in block


class HeadingRule(Rule):
    kind = "heading"

    def matches(self, block, parser):
        return "\n" not in block and len(block) <= 70 and block.endswith(":")


# ---------- the parser ties them together ----------

def blocks(file):
    block = []
    for line in file:
        if line.strip():
            block.append(line.strip())
        elif block:
            yield "\n".join(block)
            block = []
    if block:
        yield "\n".join(block)


def items(file):
    """Split blocks further so each list line is its own block."""
    for block in blocks(file):
        if block.startswith("- "):
            yield from block.split("\n")
        else:
            yield block


class Parser:
    def __init__(self, handler):
        self.handler = handler
        self.rules = [ListRule(), ListItemRule(), TitleRule(), HeadingRule(), Rule()]
        self.filters = [("emphasis", r"\*(.+?)\*")]
        self.first = True

    def parse(self, file):
        self.handler.start("document")
        for block in items(file):
            block = self.handler.escape(block)      # before our own tags go in
            for kind, pattern in self.filters:
                block = re.sub(pattern, self.handler.sub(kind), block)
            for rule in self.rules:
                if rule.matches(block, self) and rule.apply(block, self.handler):
                    break
            self.first = False
        self.rules[0].apply("", self.handler)   # close a list left open at the end
        self.handler.end("document")


if __name__ == "__main__":
    Parser(HTMLHandler()).parse(sys.stdin)
