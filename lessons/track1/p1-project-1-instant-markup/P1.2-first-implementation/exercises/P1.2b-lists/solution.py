import html
import re
import sys


def blocks(file):
    block = []
    for line in file:
        if line.strip():
            block.append(line.strip())
        elif block:
            yield block              # this version yields the list of lines
            block = []
    if block:
        yield block


def inline(text):
    """Escape the text, then add emphasis tags."""
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", html.escape(text))


def is_list(lines):
    return all(line.startswith("- ") for line in lines)


def convert(file):
    out = []
    title = None
    for lines in blocks(file):
        if title is None:
            title = " ".join(lines)
            out.append(f"<h1>{inline(title)}</h1>")
        elif is_list(lines):
            out.append("<ul>")
            for line in lines:
                out.append(f"  <li>{inline(line[2:])}</li>")   # drop the "- "
            out.append("</ul>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    head = f"<html><head><title>{html.escape(title or 'Untitled')}</title></head><body>"
    return "\n".join([head, *out, "</body></html>"])


if __name__ == "__main__":
    print(convert(sys.stdin))
