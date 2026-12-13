# --- src/intrusion_watch/alerts.py ---
"""Send alerts to the console and a webhook, without repeating ourselves."""

from __future__ import annotations

import ipaddress
import json
import sys
import tomllib
import urllib.request
from collections.abc import Iterable
from datetime import datetime, timedelta
from pathlib import Path
from typing import TextIO

from intrusion_watch.rules import Alert


def allowlist_from_toml(path: Path | str) -> list[str]:
    """Read [allowlist] addresses from the same TOML file as the thresholds."""
    data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
    return list(data.get("allowlist", {}).get("addresses", []))


class AlertSink:
    """Deliver alerts. Duplicates for the same IP and rule are held back during a cooldown."""

    def __init__(self, *, webhook_url: str | None = None, cooldown_seconds: int = 600,
                 allowlist: Iterable[str] = (), out: TextIO | None = None,
                 timeout: float = 5.0) -> None:
        self.webhook_url = webhook_url
        self.cooldown = timedelta(seconds=cooldown_seconds)
        self.allowlist = [ipaddress.ip_network(net, strict=False) for net in allowlist]
        self.out = out or sys.stdout
        self.timeout = timeout
        self._last_sent: dict[tuple[str, str], datetime] = {}
        self.sent = 0
        self.suppressed = 0

    def is_allowlisted(self, ip: str) -> bool:
        try:
            address = ipaddress.ip_address(ip)
        except ValueError:
            return False
        return any(address in net for net in self.allowlist)

    def handle(self, an_alert: Alert) -> bool:
        """Send the an_alert unless it is allowlisted or a recent duplicate. Return True if sent."""
        key = (an_alert.ip, an_alert.rule)
        last = self._last_sent.get(key)
        if self.is_allowlisted(an_alert.ip) or (last is not None and an_alert.time - last < self.cooldown):
            self.suppressed += 1
            return False
        self._last_sent[key] = an_alert.time
        text = f"[{an_alert.time:%Y-%m-%d %H:%M:%S}] {an_alert.rule} from {an_alert.ip}: {an_alert.detail}"
        print(text, file=self.out, flush=True)
        if self.webhook_url:
            self._post(text, an_alert)
        self.sent += 1
        return True

    def _post(self, text: str, an_alert: Alert) -> None:
        # "text" is what Slack reads, "content" is what Discord reads
        body = json.dumps({"text": text, "content": text, "rule": an_alert.rule, "ip": an_alert.ip})
        request = urllib.request.Request(
            self.webhook_url or "", data=body.encode(), method="POST",
            headers={"Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                response.read()
        except OSError as exc:  # never let a dead webhook stop monitoring
            print(f"webhook failed: {exc}", file=sys.stderr)

# --- src/intrusion_watch/cli.py ---
"""Command-line entry point."""

import argparse
import os
from pathlib import Path

from intrusion_watch import __version__
from intrusion_watch.alerts import AlertSink, allowlist_from_toml
from intrusion_watch.follow import follow
from intrusion_watch.parser import Event, parse_file, parse_line
from intrusion_watch.report import format_table, summarize
from intrusion_watch.rules import Config, RuleEngine


def load_config(path: Path | None) -> Config:
    return Config.from_toml(path) if path else Config()


def cmd_report(args: argparse.Namespace) -> int:
    """Analyse log files. Exit code 1 when anything was flagged."""
    events: list[Event] = []
    skipped = 0
    for path in args.logfiles:
        found, bad = parse_file(path, args.year)
        events += found
        skipped += bad
    alerts = RuleEngine(load_config(args.config)).run(events)
    print(format_table(summarize(alerts, events)))
    print(f"\n{len(events)} events, {len(alerts)} alerts, {skipped} lines skipped")
    return 1 if alerts else 0


def cmd_watch(args: argparse.Namespace) -> int:
    """Follow a log file and an_alert as new lines arrive. Stop with Ctrl+C."""
    engine = RuleEngine(load_config(args.config))
    sink = AlertSink(
        webhook_url=args.webhook or os.environ.get("IWATCH_WEBHOOK"),
        cooldown_seconds=args.cooldown,
        allowlist=allowlist_from_toml(args.config) if args.config else (),
    )
    print(f"Watching {args.logfile} (Ctrl+C to stop)")
    try:
        for line in follow(args.logfile, from_start=args.from_start):
            event = parse_line(line)
            if event is not None:
                for an_alert in engine.process(event):
                    sink.handle(an_alert)
    except KeyboardInterrupt:
        pass
    print(f"\nStopped. {sink.sent} alerts sent, {sink.suppressed} suppressed.")
    return 0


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
    watch = sub.add_parser("watch", help="follow a log file and an_alert as it grows")
    watch.add_argument("logfile", type=Path)
    watch.add_argument("--config", type=Path, help="TOML file with thresholds and allowlist")
    watch.add_argument("--webhook", help="Slack or Discord webhook URL (or set IWATCH_WEBHOOK)")
    watch.add_argument("--cooldown", type=int, default=600, help="seconds between repeat alerts")
    watch.add_argument("--from-start", action="store_true", help="read the existing file first")
    args = parser.parse_args(argv)
    if args.command == "report":
        return cmd_report(args)
    if args.command == "watch":
        return cmd_watch(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# --- tests/test_alerts.py ---
import io
import json
import threading
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, HTTPServer

from intrusion_watch.alerts import AlertSink
from intrusion_watch.rules import Alert

T0 = datetime(2026, 11, 3, 21, 0, 0)


def an_alert(seconds: int, rule: str = "brute_force", ip: str = "203.0.113.7") -> Alert:
    return Alert(rule, ip, T0 + timedelta(seconds=seconds), "test")


def test_cooldown_suppresses_duplicates() -> None:
    sink = AlertSink(cooldown_seconds=600, out=io.StringIO())
    results = [sink.handle(an_alert(0)), sink.handle(an_alert(60)), sink.handle(an_alert(0, rule="spraying")),
               sink.handle(an_alert(700))]
    assert results == [True, False, True, True]
    assert (sink.sent, sink.suppressed) == (3, 1)


def test_allowlisted_addresses_are_ignored() -> None:
    sink = AlertSink(allowlist=["192.0.2.0/24"], out=io.StringIO())
    assert sink.handle(an_alert(0, ip="192.0.2.10")) is False
    assert sink.handle(an_alert(0, ip="203.0.113.7")) is True


def test_webhook_receives_json() -> None:
    received: list[dict] = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            length = int(self.headers["Content-Length"])
            received.append(json.loads(self.rfile.read(length)))
            self.send_response(204)
            self.end_headers()

        def log_message(self, *args: object) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.handle_request, daemon=True).start()
    sink = AlertSink(webhook_url=f"http://127.0.0.1:{server.server_port}/hook", out=io.StringIO())
    sink.handle(an_alert(0))
    server.server_close()
    assert received[0]["rule"] == "brute_force"
    assert "203.0.113.7" in received[0]["text"]


def test_dead_webhook_does_not_raise() -> None:
    sink = AlertSink(webhook_url="http://127.0.0.1:9/hook", timeout=0.5, out=io.StringIO())
    assert sink.handle(an_alert(0)) is True
