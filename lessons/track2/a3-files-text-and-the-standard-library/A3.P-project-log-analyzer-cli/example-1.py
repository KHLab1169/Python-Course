import re
from datetime import datetime

LINE = re.compile(r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" (?P<status>\d{3}) (?P<size>\d+|-)')

def parse(line):
    m = LINE.match(line)
    if not m:
        return None
    rec = m.groupdict()
    rec["time"] = datetime.strptime(rec["time"], "%d/%b/%Y:%H:%M:%S %z")
    rec["status"] = int(rec["status"])
    rec["size"] = 0 if rec["size"] == "-" else int(rec["size"])
    return rec

sample = [
    '203.0.113.9 - - [20/Nov/2026:09:14:02 +0000] "GET /index.html HTTP/1.1" 200 5120',
    '198.51.100.4 - - [20/Nov/2026:09:14:05 +0000] "POST /login HTTP/1.1" 401 -',
    'this line is broken',
]
for line in sample:
    rec = parse(line)
    print(rec and f"{rec['time']:%H:%M:%S} {rec['method']} {rec['path']} -> {rec['status']} ({rec['size']} bytes)")