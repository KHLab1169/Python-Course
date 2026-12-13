import re

LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Z]+) (?P<source>[\w.-]+): (?P<message>\S+)$"
)


def parse(line):
    m = LINE.match(line.strip())
    return m.groupdict() if m else None


if __name__ == "__main__":
    lines = [
        "2026-10-31 12:00:01 ERROR db: timeout",
        "2026-10-31 12:00:02 INFO web: GET /health 200",
        "garbage line",
    ]
    for line in lines:
        print(parse(line))
    assert parse(lines[0]) == {"date": "2026-10-31", "time": "12:00:01", "level": "ERROR",
                               "source": "db", "message": "timeout"}
    assert parse(lines[2]) is None
