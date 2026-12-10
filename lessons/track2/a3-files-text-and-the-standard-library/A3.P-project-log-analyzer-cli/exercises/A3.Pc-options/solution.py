"""logtool: summarise an application log.

README example:
    $ python logtool.py app.log --since 2026-10-31T10:00 --level WARNING
    $ python logtool.py app.log --json > report.json
"""
import argparse
import json
import re
import sys
import tempfile
from collections import Counter
from datetime import datetime
from pathlib import Path

LEVELS = {"DEBUG": 10, "INFO": 20, "WARNING": 30, "ERROR": 40, "CRITICAL": 50}

LINE = re.compile(
    r"^(?P<date>\d{4}-\d{2}-\d{2}) (?P<time>\d{2}:\d{2}:\d{2}) "
    r"(?P<level>[A-Z]+) (?P<source>[\w.-]+): (?P<message>.*)$"
)


def parse_line(line):
    m = LINE.match(line.rstrip("\n"))
    return m.groupdict() if m else None

def analyze(path, since=None, min_level="DEBUG"):
    floor = LEVELS[min_level]
    errors, err_hour, all_hour, per_minute = Counter(), Counter(), Counter(), Counter()
    malformed = kept = 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            e = parse_line(line)
            if e is None:
                malformed += line.strip() != ""
                continue
            if LEVELS.get(e["level"], 0) < floor:
                continue
            if since and datetime.fromisoformat(f"{e['date']}T{e['time']}") < since:
                continue
            kept += 1
            hour = f"{e['date']} {e['time'][:2]}:00"
            all_hour[hour] += 1
            per_minute[f"{e['date']} {e['time'][:5]}"] += 1
            if e["level"] in ("ERROR", "CRITICAL"):
                errors[f"{e['source']}: {e['message']}"] += 1
                err_hour[hour] += 1
    busiest = per_minute.most_common(1)
    return {
        "lines_kept": kept,
        "malformed": malformed,
        "top_errors": [{"message": m, "count": n} for m, n in errors.most_common(10)],
        "error_rate_per_hour": {h: round(err_hour[h] / n, 4) for h, n in sorted(all_hour.items())},
        "busiest_minute": {"minute": busiest[0][0], "lines": busiest[0][1]} if busiest else None,
    }


def main(argv=None):
    p = argparse.ArgumentParser(prog="logtool", description="Summarise an application log.")
    p.add_argument("logfile", type=Path)
    p.add_argument("--since", type=datetime.fromisoformat, help="ignore lines before this ISO time")
    p.add_argument("--level", choices=list(LEVELS), default="DEBUG", help="minimum level to include")
    p.add_argument("--json", action="store_true", help="print the report as JSON")
    args = p.parse_args(argv)
    if not args.logfile.is_file():
        print(f"logtool: no such file: {args.logfile}", file=sys.stderr)
        return 2
    report = analyze(args.logfile, args.since, args.level)
    if args.json:
        print(json.dumps(report, indent=2))
        return 0
    print(f"{report['lines_kept']} lines kept, {report['malformed']} malformed")
    for item in report["top_errors"]:
        print(f"  {item['count']:>6}  {item['message']}")
    for hour, rate in report["error_rate_per_hour"].items():
        print(f"  {hour}  errors {rate:6.1%}")
    if report["busiest_minute"]:
        print("Busiest minute:", report["busiest_minute"]["minute"])
    return 0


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
    if len(sys.argv) > 1:
        sys.exit(main())
    with tempfile.TemporaryDirectory() as tmp:
        log = Path(tmp) / "app.log"
        write_sample_log(log)
        main([str(log), "--since", "2026-10-31T11:00", "--level", "WARNING"])
        report = analyze(log, datetime(2026, 10, 31, 11), "ERROR")
        assert all(h >= "2026-10-31 11:00" for h in report["error_rate_per_hour"])
        assert main([str(log), "--json"]) == 0