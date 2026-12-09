import re

text = "Halloween is 31/10/2026 and the course ends 15/03/2027."

# Groups: (day) / (month) / (year)
pattern = r"(\d{2})/(\d{2})/(\d{4})"
new_text = re.sub(pattern, r"\3-\2-\1", text)

print(new_text)