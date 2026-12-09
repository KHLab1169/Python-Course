import html
import re

def blocks(lines):
    block = []
    for line in lines:
        if line.strip():
            block.append(line.strip())
        elif block:
            yield block
            block = []
    if block:
        yield block

def inline(text):
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", html.escape(text))

def convert(text):
    parts = list(blocks(text.splitlines()))
    title = " ".join(parts[0])
    out = [f"<html><head><title>{html.escape(title)}</title></head><body>", f"<h1>{inline(title)}</h1>"]
    for lines in parts[1:]:
        if all(line.startswith("- ") for line in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    out.append("</body></html>")
    return "\n".join(out)

print(convert("""My *first* page

Tea & cake are served at <4pm>.

- green tea
- lemon *cake*
"""))