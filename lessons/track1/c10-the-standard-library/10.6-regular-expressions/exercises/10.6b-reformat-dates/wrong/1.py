import re

text = "Halloween is 31/10/2026 and the course ends 15/03/2027."
print(re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\1-\2-\3", text))
