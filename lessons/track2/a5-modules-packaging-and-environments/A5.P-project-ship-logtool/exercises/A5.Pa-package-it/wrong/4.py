# --- pyproject.toml ---
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "logtool"
version = "0.1.0"
description = "Summarise application logs: top errors, error rate, busiest minute"
readme = "README.md"
requires-python = ">=3.12"
license = "MIT"

[project.scripts]
logtool = "logtool.cli:main"

# --- README.md ---
# logtool
Summarise application logs. The full README is written in the next step.

# --- src/logtool/__init__.py ---
"""logtool: summarise application logs."""
from .parser import Entry, parse_line, summarize

__all__ = ["Entry", "parse_line", "summarize"]

# --- src/logtool/parser.py ---
import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime

LINE = re.compile(r"(?P<ts>\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (?P<level>[A-Z]+) (?P<msg>.*)")


@dataclass(frozen=True)
class Entry:
    ts: datetime
    level: str
    msg: str


def parse_line(line):
    """Return an Entry, or None for a malformed line."""
    m = LINE.match(line.strip())
    if not m:
        return None
    return Entry(datetime.fromisoformat(m["ts"]), m["level"], m["msg"])


def summarize(lines, since=None, level=None, top=10):
    total = malformed = 0
    errors, per_hour, per_minute = Counter(), Counter(), Counter()
    for line in lines:
        entry = parse_line(line)
        if entry is None:
            malformed += 1
            print("skipped", line)
            continue
        if (since and entry.ts < since) or (level and entry.level != level):
            continue
        total += 1
        per_minute[entry.ts.strftime("%Y-%m-%d %H:%M")] += 1
        if entry.level == "ERROR":
            errors[entry.msg] += 1
            per_hour[entry.ts.strftime("%Y-%m-%d %H:00")] += 1
    busiest = per_minute.most_common(1)
    return {
        "lines": total,
        "malformed": malformed,
        "top_errors": errors.most_common(top),
        "errors_per_hour": dict(sorted(per_hour.items())),
        "busiest_minute": busiest[0] if busiest else None,
    }

# --- src/logtool/cli.py ---
import argparse
import json
import sys
from datetime import datetime

from .parser import summarize


def main(argv=None):
    p = argparse.ArgumentParser(prog="logtool", description="Summarise a log file.")
    p.add_argument("path", help="log file to read")
    p.add_argument("--since", type=datetime.fromisoformat, help="ignore lines before this date")
    p.add_argument("--level", help="only count this level, such as ERROR")
    p.add_argument("--top", type=int, default=10, help="how many errors to list")
    p.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = p.parse_args(argv)
    try:
        with open(args.path, encoding="utf-8") as f:   # read lazily, line by line
            report = summarize(f, args.since, args.level, args.top)
    except FileNotFoundError:
        print(f"logtool: {args.path}: no such file", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(report, indent=2))
        return 0
    print(f"Lines: {report['lines']:,}  malformed: {report['malformed']}")
    print("Top errors:")
    for msg, count in report["top_errors"]:
        print(f"  {count:4}  {msg}")
    if report["busiest_minute"]:
        minute, count = report["busiest_minute"]
        print(f"Busiest minute: {minute} ({count} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# --- $ terminal ---
# pip install -e .
# logtool app.log
# logtool app.log --level ERROR --since 2026-10-31 --json
