raw = "  YES\n"
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))

raw = " y "
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))

raw = "maybe"
answer = raw.strip().lower()
print(repr(raw), "->", repr(answer), "agreed:", answer in ("yes", "y"))