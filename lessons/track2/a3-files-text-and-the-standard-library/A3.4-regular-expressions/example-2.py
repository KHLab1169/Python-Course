import re

html = '<b>tea</b> and <b>cake</b>'
print(re.findall(r"<b>(.*)</b>", html))
print(re.findall(r"<b>(.*?)</b>", html))

PHONE = re.compile(r"""
    ^\(?(?P<area>\d{3})\)?   # area code, brackets optional
    [\s.-]?                  # optional separator
    (?P<exchange>\d{3})
    [\s.-]?
    (?P<line>\d{4})$
""", re.VERBOSE)
for raw in ["(416) 555-0199", "416.555.0199", "4165550199", "416-55-0199"]:
    m = PHONE.match(raw)
    print(f"{raw:16}", f"{m['area']}-{m['exchange']}-{m['line']}" if m else "invalid")