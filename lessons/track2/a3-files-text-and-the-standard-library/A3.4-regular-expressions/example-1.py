import re

LOG = re.compile(r"(?P<time>\d{2}:\d{2}) (?P<level>[A-Z]+) (?P<msg>.*)")
lines = ["09:14 ERROR disk full", "09:15 INFO retrying", "garbage line"]
for line in lines:
    m = LOG.fullmatch(line)
    print(m.groupdict() if m else f"no match: {line!r}")

text = "Contact ada@example.com or ben.ng@mail.example.org today."
for m in re.finditer(r"[\w.]+@[\w.]+\.\w+", text):
    print(f"{m.group()} at {m.start()}-{m.end()}")

def to_celsius(m):
    return f"{(float(m['f']) - 32) * 5 / 9:.0f}°C"
print(re.sub(r"(?P<f>\d+(\.\d+)?)°F", to_celsius, "Highs of 86°F, lows of 59°F."))
print(re.sub(r"(\d{4})-(\d{2})-(\d{2})", r"\3/\2/\1", "due 2026-11-20"))