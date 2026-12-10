import re
import tempfile
from collections import Counter
from pathlib import Path

LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Z]+) (?P<source>[\w.-]+): (?P<message>.*)$"
)


def parse_line(line):
    m = LINE.match(line.rstrip("\n"))
    return m.groupdict() if m else None

def scan(path):
    """Read a log lazily. Return (level counts, parsed count, malformed count)."""
    levels = Counter()
    parsed = malformed = 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if not line.strip():
                continue
            entry = parse_line(line)
            if entry is None:
                malformed += 1
                continue
            parsed += 1
            levels[entry["level"]] += 1
    return levels, parsed, malformed


def write_sample_log(path, lines=5000, seed=7):
    """Write a deterministic fake log with a few malformed lines."""
    import random
    rng = random.Random(seed)
    levels = ["INFO"] * 12 + ["WARNING"] * 3 + ["ERROR"] * 2 + ["DEBUG"] * 3
    errors = ["db: timeout", "db: deadlock detected", "auth: token expired", "cache: miss storm", "web: upstream 502"]
    with open(path, "w", encoding="utf-8") as f:
        for i in range(lines):
            if i % 997 == 0:
                f.write("### corrupted line ###\n")
                continue
            hour, minute, second = 9 + i // 1200, (i // 20) % 60, i % 60
            level = rng.choice(levels)
            msg = rng.choice(errors) if level == "ERROR" else f"web: GET /item/{rng.randint(1, 50)} 200"
            f.write(f"2026-10-31 {hour:02d}:{minute:02d}:{second:02d} {level} {msg}\n")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "app.log"
        write_sample_log(path)
        levels, parsed, malformed = scan(path)
        print(f"parsed {parsed}, malformed {malformed}")
        print(dict(levels))
        assert parsed + malformed == 5000 and malformed == 6