import contextlib, io, re
import pytest
from pathlib import Path

data = Path("scenarios")
data.mkdir(exist_ok=True)
(data / "brute_force.log").write_text("".join(
    f"Nov 20 09:00:{s:02d} web1 sshd[1]: Failed password for root from 203.0.113.9 port 5{s} ssh2\n" for s in range(0, 30, 5)))
(data / "typo_then_login.log").write_text(
    "Nov 20 09:00:00 web1 sshd[2]: Failed password for noor from 198.51.100.4 port 1 ssh2\n"
    "Nov 20 09:00:04 web1 sshd[2]: Failed password for noor from 198.51.100.4 port 2 ssh2\n"
    "Nov 20 09:00:09 web1 sshd[2]: Accepted password for noor from 198.51.100.4 port 3 ssh2\n")
(data / "noise.log").write_text("Nov 20 09:00:00 web1 CRON[9]: (root) CMD (backup)\n" * 50)

Path("test_scenarios.py").write_text('''
import re
from collections import defaultdict, deque
from datetime import datetime
from pathlib import Path
import pytest

FAILED = re.compile(r"^(\\w{3} \\d+ [\\d:]+) .*Failed password for (?:invalid user )?\\S+ from ([\\d.]+)")

def detect(lines, threshold=5, window=60):
    recent, alerts = defaultdict(deque), []
    for line in lines:
        if m := FAILED.search(line):
            t = datetime.strptime("2026 " + m[1], "%Y %b %d %H:%M:%S")
            q = recent[m[2]]
            q.append(t)
            while (t - q[0]).seconds > window:
                q.popleft()
            if len(q) == threshold:
                alerts.append(("brute-force", m[2]))
    return alerts

@pytest.mark.parametrize("scenario, expected", [
    ("brute_force.log", [("brute-force", "203.0.113.9")]),
    ("typo_then_login.log", []),
    ("noise.log", []),
])
def test_scenario(scenario, expected):
    lines = (Path("scenarios") / scenario).read_text().splitlines()
    assert detect(lines) == expected
''')
out = io.StringIO()
with contextlib.redirect_stdout(out):
    pytest.main(["-v", "-p", "no:cacheprovider", "test_scenarios.py"])
for line in out.getvalue().splitlines():
    if "PASSED" in line or "FAILED" in line:
        print(re.sub(r"\s+\[\s*\d+%\]", "", line).replace("test_scenarios.py::", ""))