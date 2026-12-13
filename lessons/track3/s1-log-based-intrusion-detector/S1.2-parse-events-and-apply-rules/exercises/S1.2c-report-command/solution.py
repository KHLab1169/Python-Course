# --- src/intrusion_watch/report.py ---
"""Summarise alerts per IP address."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import datetime

from intrusion_watch.parser import Event
from intrusion_watch.rules import Alert


@dataclass
class Offender:
    ip: str
    alerts: int = 0
    rules: set[str] = field(default_factory=set)
    first_seen: datetime | None = None
    last_seen: datetime | None = None


def summarize(alerts: Iterable[Alert], events: Iterable[Event]) -> list[Offender]:
    """Group alerts by IP, most alerts first. Seen times come from all events."""
    offenders: dict[str, Offender] = {}
    for alert in alerts:
        o = offenders.setdefault(alert.ip, Offender(alert.ip))
        o.alerts += 1
        o.rules.add(alert.rule)
    for ev in events:
        found = offenders.get(ev.ip)
        if found is None:
            continue
        found.first_seen = ev.time if found.first_seen is None else min(found.first_seen, ev.time)
        found.last_seen = ev.time if found.last_seen is None else max(found.last_seen, ev.time)
    return sorted(offenders.values(), key=lambda o: (-o.alerts, o.ip))


def format_table(offenders: list[Offender]) -> str:
    """Return a plain-text table, or a short message when there is nothing to show."""
    if not offenders:
        return "No suspicious activity found."
    fmt = "%Y-%m-%d %H:%M:%S"
    lines = [f"{'IP':<16} {'ALERTS':>6}  {'FIRST SEEN':<19}  {'LAST SEEN':<19}  RULES"]
    for o in offenders:
        first = o.first_seen.strftime(fmt) if o.first_seen else "-"
        last = o.last_seen.strftime(fmt) if o.last_seen else "-"
        lines.append(f"{o.ip:<16} {o.alerts:>6}  {first:<19}  {last:<19}  {', '.join(sorted(o.rules))}")
    return "\n".join(lines)

# --- src/intrusion_watch/cli.py ---
"""Command-line entry point."""

import argparse
from pathlib import Path

from intrusion_watch import __version__
from intrusion_watch.parser import Event, parse_file
from intrusion_watch.report import format_table, summarize
from intrusion_watch.rules import Config, RuleEngine


def cmd_report(args: argparse.Namespace) -> int:
    """Analyse log files. Exit code 1 when anything was flagged, so cron and CI can react."""
    config = Config.from_toml(args.config) if args.config else Config()
    events: list[Event] = []
    skipped = 0
    for path in args.logfiles:
        found, bad = parse_file(path, args.year)
        events += found
        skipped += bad
    alerts = RuleEngine(config).run(events)
    print(format_table(summarize(alerts, events)))
    print(f"\n{len(events)} events, {len(alerts)} alerts, {skipped} lines skipped")
    return 1 if alerts else 0


def main(argv: list[str] | None = None) -> int:
    """Run the command line and return an exit code."""
    parser = argparse.ArgumentParser(
        prog="intrusion-watch",
        description="Flag suspicious patterns in your own server logs.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command")
    rep = sub.add_parser("report", help="analyse one or more log files")
    rep.add_argument("logfiles", nargs="+", type=Path)
    rep.add_argument("--config", type=Path, help="TOML file with thresholds")
    rep.add_argument("--year", type=int, help="year for syslog timestamps (default: this year)")
    args = parser.parse_args(argv)
    if args.command == "report":
        return cmd_report(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# --- tests/test_report.py ---
from pathlib import Path

from intrusion_watch.cli import main

ROOT = Path(__file__).parent.parent


def test_report_on_sample_logs(capsys) -> None:
    code = main(["report", str(ROOT / "sample_logs/auth.log"), str(ROOT / "sample_logs/access.log"),
                 "--config", str(ROOT / "iwatch.toml"), "--year", "2026"])
    out = capsys.readouterr().out
    print(out)
    assert code == 1
    rows = out.splitlines()
    assert rows[1].startswith("203.0.113.7") and "brute_force, spraying" in rows[1]
    assert rows[2].startswith("198.51.100.77")
    assert "28 events, 3 alerts, 2 lines skipped" in out


def test_clean_log_exits_zero(tmp_path: Path, capsys) -> None:
    log = tmp_path / "auth.log"
    log.write_text("Nov  3 21:20:11 web1 sshd[2301]: Accepted publickey for noor from 192.0.2.10 port 50022 ssh2\n")
    assert main(["report", str(log)]) == 0
    assert "No suspicious activity found." in capsys.readouterr().out