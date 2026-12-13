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

def analyze(path):
    errors, err_hour, all_hour, per_minute = Counter(), Counter(), Counter(), Counter()
    malformed = 0
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            entry = parse_line(line)
            if entry is None:
                malformed += line.strip() != ""
                continue
            hour = f"{entry['date']} {entry['time'][:2]}:00"
            all_hour[hour] += 1
            per_minute[f"{entry['date']} {entry['time'][:5]}"] += 1
            if entry["level"] == "ERROR":
                errors[f"{entry['source']}: {entry['message']}"] += 1
                err_hour[hour] += 1
    return {
        "top_errors": errors.most_common(10),
        "error_rate_per_hour": {h: round(err_hour[h] / sum(all_hour.values()), 4) for h, n in sorted(all_hour.items())},
        "busiest_minute": per_minute.most_common(1)[0] if per_minute else None,
        "malformed": malformed,
    }


def print_report(report):
    print("Top errors")
    for message, n in report["top_errors"]:
        print(f"  {n:>6}  {message}")
    print("Error rate per hour")
    for hour, rate in report["error_rate_per_hour"].items():
        print(f"  {hour}  {rate:6.1%}")
    minute, n = report["busiest_minute"]
    print(f"Busiest minute: {minute} with {n} lines")
    print(f"Malformed lines: {report['malformed']}")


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
        report = analyze(path)
        print_report(report)
        assert len(report["top_errors"]) == 5
        assert all(0 <= r <= 1 for r in report["error_rate_per_hour"].values())
