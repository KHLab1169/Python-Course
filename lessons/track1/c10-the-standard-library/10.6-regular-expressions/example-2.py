import re

messy = "Call  555-0101 or (555) 0199,  ask   for Ada"
print(re.sub(r"\s+", " ", messy))
print(re.findall(r"\(?(\d{3})\)?[ -]?(\d{4})", messy))

dates = "Due 11/20/2026, paid 12/01/2026"
print(re.sub(r"(\d\d)/(\d\d)/(\d{4})", r"\3-\1-\2", dates))

print(re.split(r"[,;]\s*", "apples, pears;plums ,  figs"))
print(re.sub(r"\b(\w)(\w*)", lambda m: m.group(1).upper() + m.group(2), "the quick brown fox"))