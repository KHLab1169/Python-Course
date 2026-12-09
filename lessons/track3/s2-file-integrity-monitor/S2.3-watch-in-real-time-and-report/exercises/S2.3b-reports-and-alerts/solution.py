# --- src/integrity_guard/report.py ---
"""Readable reports and webhook alerts for detected changes."""

from __future__ import annotations

import json
import sys
import urllib.request
from collections import Counter
from datetime import datetime

from integrity_guard.compare import Change
from integrity_guard.policy import Policy


def render_markdown(changes: list[Change], *, when: datetime | None = None,
                    title: str = "Integrity report") -> str:
    """A Markdown report: summary line, then one table row per change."""
    when = when or datetime.now()
    lines = [f"# {title}", "", f"Checked {when:%Y-%m-%d %H:%M}.", ""]
    if not changes:
        return "\n".join(lines + ["No changes detected."]) + "\n"
    counts = Counter(c.kind for c in changes)
    lines.append(", ".join(f"{counts[k]} {k}" for k in ("added", "removed", "modified") if counts[k]) + ".")
    lines += ["", "| Change | Path | Details |", "|---|---|---|"]
    for c in changes:
        lines.append(f"| {c.kind} | `{c.path}` | {', '.join(c.attributes) or '-'} |")
    return "\n".join(lines) + "\n"


def high_priority(changes: list[Change], policy: Policy) -> list[Change]:
    """Changes inside folders the policy marks as high priority."""
    result = []
    for change in changes:
        rule = policy.rule_for(change.path)
        if rule is not None and rule.priority == "high":
            result.append(change)
    return result


def send_webhook(url: str, changes: list[Change], *, timeout: float = 5.0) -> bool:
    """Post a short summary (Slack reads "text", Discord reads "content"). Return True on success."""
    shown = [c.describe() for c in changes[:10]]
    if len(changes) > 10:
        shown.append(f"... and {len(changes) - 10} more")
    text = "integrity-guard: high-priority files changed\n" + "\n".join(shown)
    body = json.dumps({"text": text, "content": text}).encode()
    request = urllib.request.Request(url, data=body, method="POST",
                                     headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            response.read()
        return True
    except OSError as exc:
        print(f"webhook failed: {exc}", file=sys.stderr)
        return False

# --- tests/test_report.py ---
import json
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from integrity_guard.compare import Change
from integrity_guard.policy import load_policy
from integrity_guard.report import high_priority, render_markdown, send_webhook

CHANGES = [Change("/srv/etc/app.conf", "modified", ("mode",)), Change("/srv/www/new.html", "added")]


def test_markdown_report() -> None:
    text = render_markdown(CHANGES, when=datetime(2026, 11, 3, 21, 0))
    print(text)
    assert "1 added, 1 modified." in text
    assert "| modified | `/srv/etc/app.conf` | mode |" in text
    assert "No changes detected." in render_markdown([])


def test_high_priority_filter(tmp_path: Path) -> None:
    (tmp_path / "policy.toml").write_text(
        '[[watch]]\npath = "etc"\npriority = "high"\n\n[[watch]]\npath = "www"\n')
    policy = load_policy(tmp_path / "policy.toml")
    etc, www = (str((tmp_path / d / "f").resolve()) for d in ("etc", "www"))
    changes = [Change(etc, "modified", ("sha256",)), Change(www, "added")]
    assert high_priority(changes, policy) == changes[:1]


def test_webhook_payload_and_failure() -> None:
    received: list[dict] = []

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self) -> None:
            received.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
            self.send_response(204)
            self.end_headers()

        def log_message(self, *args: object) -> None:
            pass

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.handle_request, daemon=True).start()
    assert send_webhook(f"http://127.0.0.1:{server.server_port}/", CHANGES) is True
    server.server_close()
    assert "/srv/etc/app.conf" in received[0]["text"]
    assert send_webhook("http://127.0.0.1:9/", CHANGES, timeout=0.5) is False