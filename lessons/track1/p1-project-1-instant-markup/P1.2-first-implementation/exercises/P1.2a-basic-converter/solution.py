import html
import re
import sys


def blocks(file):
    """Yield blocks of text separated by blank lines."""
    block = []
    for line in file:
        if line.strip():
            block.append(line.strip())
        elif block:
            yield "\n".join(block)
            block = []
    if block:
        yield "\n".join(block)


def emphasise(text):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)


def convert(file):
    """Return an HTML page built from the text in file."""
    body = []                                   # the HTML for each block
    title = None
    for block in blocks(file):
        text = emphasise(html.escape(block))   # escape first, then add our tags
        if title is None:                       # the first block is the title
            title = block
            body.append(f"<h1>{text}</h1>")
        else:
            body.append(f"<p>{text}</p>")
    head = f"<html><head><title>{html.escape(title or 'Untitled')}</title></head><body>"
    return "\n".join([head, *body, "</body></html>"])


if __name__ == "__main__":
    print(convert(sys.stdin))

# Usage:  python markup.py < notes.txt > notes.html
