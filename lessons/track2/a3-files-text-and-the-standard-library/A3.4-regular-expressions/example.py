import re

text = "Order #1042 shipped 2026-10-28; order #1043 pending."
print(re.findall(r"#(\d+)", text))               # only the group is returned

m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", text)
print(m.group("year"), m["month"], m.groupdict())

print(re.sub(r"\s+", " ", "too    many\n spaces"))
print(re.findall(r"<.+>", "<b>bold</b>"))         # greedy
print(re.findall(r"<.+?>", "<b>bold</b>"))        # lazy

SKU = re.compile(r"""
    ^([A-Z]{3})    # department code
    -(\d{4})$      # four-digit number
""", re.VERBOSE)
print(SKU.match("TOY-0042").groups(), SKU.match("toy-42"))