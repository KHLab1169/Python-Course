# --- src/intrusion_watch/parser.py ---
"""Turn SSH (syslog) and nginx access-log lines into LogEvent objects."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

SSHD = re.compile(
    r"^(?P<ts>\w{3}\s+\d{1,2} \d{2}:\d{2}:\d{2}) \S+ sshd\[\d+\]: "
    r"(?:(?P<failed>Failed) \S+ for (?:invalid user )?(?P<fuser>\S+)"
    r"|(?P<invalid>Invalid) user (?P<iuser>\S+)"
    r"|(?P<accepted>Accepted) \S+ for (?P<auser>\S+))"
    r" from (?P<ip>[0-9a-fA-F.:]+)"
)
NGINX = re.compile(
    r'^(?P<ip>[0-9a-fA-F.:]+) \S+ \S+ \[(?P<ts>[^\]]+)\] '
    r'"(?P<method>[A-Z]+) (?P<path>\S+) [^"]*" (?P<status>\d{3}) '
)


@dataclass(frozen=True, slots=True)
class LogEvent:
    """One thing that happened, from either log."""

    time: datetime  # naive local wall-clock time
    ip: str
    kind: str  # ssh_failed, ssh_invalid_user, ssh_accepted or http
    user: str | None = None
    path: str | None = None
    status: int | None = None


def parse_line(line: str, year: int | None = None) -> LogEvent | None:
    """Return an LogEvent for a recognised line, or None.

    Syslog timestamps have no year, so pass one (default: the current year).
    """
    line = line.rstrip("\n")
    if m := SSHD.match(line):
        stamp = f"{year or datetime.now().year} {m['ts']}"
        when = datetime.strptime(stamp, "%Y %b %d %H:%M:%S")
        if m["failed"]:
            return LogEvent(when, m["ip"], "ssh_failed", user=m["fuser"])
        if m["invalid"]:
            return LogEvent(when, m["ip"], "ssh_invalid_user", user=m["iuser"])
        return LogEvent(when, m["ip"], "ssh_accepted", user=m["auser"])
    if m := NGINX.match(line):
        # Keep the server's wall-clock time so both logs compare the same way
        when = datetime.strptime(m["ts"], "%d/%b/%Y:%H:%M:%S %z").replace(tzinfo=None)
        return LogEvent(when, m["ip"], "http", path=m["path"], status=int(m["status"]))
    return None


def parse_lines(lines: Iterable[str], year: int | None = None) -> tuple[list[LogEvent], int]:
    """Parse many lines. Return the events and how many lines were skipped."""
    events: list[LogEvent] = []
    skipped = 0
    for line in lines:
        if not line.strip():
            continue
        event = parse_line(line, year)
        if event is None:
            skipped += 1
        else:
            events.append(event)
    return events, skipped


def parse_file(path: Path | str, year: int | None = None) -> tuple[list[LogEvent], int]:
    """Parse a whole log file. Undecodable bytes are replaced, never fatal."""
    with open(path, encoding="utf-8", errors="replace") as handle:
        return parse_lines(handle, year)

# --- tests/test_parser.py ---
from pathlib import Path

from intrusion_watch.parser import parse_file, parse_line

SAMPLES = Path(__file__).parent.parent / "sample_logs"


def test_failed_password_for_invalid_user() -> None:
    line = ("Nov  3 21:14:01 web1 sshd[2101]: Failed password for invalid user admin "
            "from 203.0.113.7 port 51522 ssh2")
    event = parse_line(line, year=2026)
    assert event is not None
    assert (event.kind, event.user, event.ip) == ("ssh_failed", "admin", "203.0.113.7")
    assert event.time.isoformat() == "2026-11-03T21:14:01"


def test_invalid_user_and_accepted() -> None:
    invalid = parse_line("Nov  3 21:16:02 web1 sshd[2171]: Invalid user ubuntu from 198.51.100.40 port 40022", 2026)
    accepted = parse_line(
        "Nov  3 21:20:11 web1 sshd[2301]: Accepted publickey for noor from 192.0.2.10 port 50022 ssh2", 2026
    )
    assert invalid is not None and invalid.kind == "ssh_invalid_user" and invalid.user == "ubuntu"
    assert accepted is not None and accepted.kind == "ssh_accepted" and accepted.user == "noor"


def test_nginx_line() -> None:
    line = '198.51.100.77 - - [03/Nov/2026:21:17:00 -0500] "GET /old/page-1 HTTP/1.1" 404 153 "-" "curl/8.5"'
    event = parse_line(line)
    assert event is not None
    assert (event.kind, event.status, event.path) == ("http", 404, "/old/page-1")
    assert event.time.tzinfo is None


def test_unknown_lines_are_none() -> None:
    assert parse_line("this line is not in any log format") is None
    assert parse_line("Nov  3 21:16:03 web1 CRON[2172]: session opened for user root") is None


def test_sample_files() -> None:
    events, skipped = parse_file(SAMPLES / "auth.log", year=2026)
    assert (len(events), skipped) == (10, 1)
    events, skipped = parse_file(SAMPLES / "access.log")
    assert (len(events), skipped) == (18, 1)
