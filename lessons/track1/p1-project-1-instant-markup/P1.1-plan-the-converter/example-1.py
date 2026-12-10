def blocks(lines):
    block = []
    for line in lines:
        if line.strip():
            block.append(line.strip())
        elif block:
            yield " ".join(block)
            block = []
    if block:
        yield " ".join(block)

text = """Welcome to my page

This is the first paragraph.
It has two lines.


- tea
- cake
"""
for n, b in enumerate(blocks(text.splitlines()), 1):
    print(n, repr(b))