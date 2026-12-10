import json
import re
from collections import Counter

LINE = re.compile(r'\S+ \S+ \S+ \[[^:]+:(?P<minute>\d\d:\d\d):\d\d [^\]]+\] "\S+ (?P<path>\S+) [^"]*" (?P<status>\d{3})')

def parse_all(lines, skipped):
    for line in lines:
        m = LINE.match(line)
        if m:
            yield m["minute"], m["path"], int(m["status"])
        else:
            skipped.append(line)

def summarise(records, top=2):
    statuses, paths, minutes, total = Counter(), Counter(), Counter(), 0
    for minute, path, status in records:
        total += 1
        statuses[status // 100 * 100] += 1
        paths[path] += 1
        minutes[minute] += 1
    errors = statuses[400] + statuses[500]
    return {"requests": total, "error_rate": round(errors / total, 3), "status_classes": dict(sorted(statuses.items())),
            "top_paths": paths.most_common(top), "busiest_minute": minutes.most_common(1)[0]}

log = [f'1.2.3.4 - - [20/Nov/2026:09:{m:02d}:00 +0000] "GET {p} HTTP/1.1" {s}'
       for m, p, s in [(14, "/", 200), (14, "/login", 401), (15, "/", 200), (15, "/", 500), (15, "/cart", 200)]]
log.insert(2, "garbage")
skipped = []
report = summarise(parse_all(iter(log), skipped))
print(json.dumps(report))
print("skipped lines:", len(skipped))