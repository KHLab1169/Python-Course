import tomllib
from datetime import datetime

CONFIG = """
[brute_force]
threshold = 5
window_seconds = 60

[user_enum]
threshold = "four"
window_seconds = 300
"""

def load_rules(text):
    config, errors = tomllib.loads(text), []
    for name, rule in config.items():
        for key in ("threshold", "window_seconds"):
            value = rule.get(key)
            if not isinstance(value, int) or value <= 0:
                errors.append(f"[{name}] {key} must be a positive integer, got {value!r}")
    if errors:
        raise ValueError("; ".join(errors))
    return config

try:
    load_rules(CONFIG)
except ValueError as error:
    print("config error:", error)

def parse_time(stamp, file_year, file_month):
    t = datetime.strptime(f"{file_year} {stamp}", "%Y %b %d %H:%M:%S")
    if t.month == 12 and file_month == 1:          # December lines in a January file
        t = t.replace(year=file_year - 1)
    return t

print(parse_time("Nov 20 09:14:01", 2026, 11))
print(parse_time("Dec 31 23:59:58", 2027, 1))