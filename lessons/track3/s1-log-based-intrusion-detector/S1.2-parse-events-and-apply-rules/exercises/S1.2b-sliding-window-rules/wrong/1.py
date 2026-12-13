# --- iwatch.toml ---
# Thresholds for intrusion-watch. Tune them to your own traffic.
[brute_force]
max_failures = 5
window_seconds = 60

[spraying]
max_users = 4
window_seconds = 300

[error_burst]
max_errors = 10
window_seconds = 60
statuses = [401, 403, 404]

[allowlist]
addresses = ["127.0.0.1/32", "192.0.2.10/32"]

# --- src/intrusion_watch/rules.py ---
"""Sliding-window rules that turn events into alerts."""

from __future__ import annotations

import tomllib
from collections import defaultdict, deque
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

from intrusion_watch.parser import Event

FAILED_KINDS = {"ssh_failed", "ssh_invalid_user"}


@dataclass(frozen=True)
class Alert:
    rule: str
    ip: str
    time: datetime
    detail: str


@dataclass(frozen=True)
class Config:
    max_failures: int = 5
    failure_window: int = 60
    max_users: int = 4
    user_window: int = 300
    max_errors: int = 10
    error_window: int = 60
    error_statuses: frozenset[int] = frozenset({401, 403, 404})

    @classmethod
    def from_toml(cls, path: Path | str) -> Config:
        """Read thresholds from a TOML file. Missing keys keep their defaults."""
        data = tomllib.loads(Path(path).read_text(encoding="utf-8"))
        bf, sp, eb = (data.get(k, {}) for k in ("brute_force", "spraying", "error_burst"))
        d = cls()
        return cls(
            max_failures=bf.get("max_failures", d.max_failures),
            failure_window=bf.get("window_seconds", d.failure_window),
            max_users=sp.get("max_users", d.max_users),
            user_window=sp.get("window_seconds", d.user_window),
            max_errors=eb.get("max_errors", d.max_errors),
            error_window=eb.get("window_seconds", d.error_window),
            error_statuses=frozenset(eb.get("statuses", d.error_statuses)),
        )


class Window:
    """Items seen in the last `seconds`, oldest first."""

    def __init__(self, seconds: int) -> None:
        self.span = timedelta(seconds=seconds)
        self.items: deque[tuple[datetime, str]] = deque()

    def add(self, when: datetime, value: str = "") -> None:
        self.items.append((when, value))
        while self.items and when - self.items[0][0] > self.span:
            self.items.popleft()

    def __len__(self) -> int:
        return len(self.items)

    def distinct(self) -> int:
        return len({value for _, value in self.items})


class RuleEngine:
    """Feed events in time order; get alerts back."""

    def __init__(self, config: Config | None = None) -> None:
        self.config = c = config or Config()
        self._failures: defaultdict[str, Window] = defaultdict(lambda: Window(c.failure_window))
        self._users: defaultdict[str, Window] = defaultdict(lambda: Window(c.user_window))
        self._errors: defaultdict[str, Window] = defaultdict(lambda: Window(c.error_window))

    def process(self, ev: Event) -> list[Alert]:
        c, alerts = self.config, []
        if ev.kind in FAILED_KINDS:
            fails = self._failures[ev.ip]
            fails.add(ev.time)
            if len(fails) == c.max_failures:  # alert once, when the threshold is reached
                alerts.append(Alert("brute_force", ev.ip, ev.time,
                                    f"{len(fails)} failed_event logins in {c.failure_window}s"))
            users = self._users[ev.ip]
            before = users.distinct()
            users.add(ev.time, ev.user or "?")
            if before < c.max_users <= users.distinct():
                alerts.append(Alert("spraying", ev.ip, ev.time,
                                    f"{users.distinct()} usernames tried in {c.user_window}s"))
        elif ev.kind == "http" and ev.status in c.error_statuses:
            errors = self._errors[ev.ip]
            errors.add(ev.time)
            if len(errors) == c.max_errors:
                alerts.append(Alert("error_burst", ev.ip, ev.time,
                                    f"{len(errors)} error responses in {c.error_window}s"))
        return alerts

    def run(self, events: Iterable[Event]) -> list[Alert]:
        """Process a batch of events in time order."""
        return [a for ev in sorted(events, key=lambda e: e.time) for a in self.process(ev)]

# --- tests/test_rules.py ---
from datetime import datetime, timedelta
from pathlib import Path

from intrusion_watch.parser import Event, parse_file
from intrusion_watch.rules import Config, RuleEngine

ROOT = Path(__file__).parent.parent
T0 = datetime(2026, 11, 3, 21, 0, 0)


def failed_event(seconds: int, user: str = "root", ip: str = "203.0.113.7") -> Event:
    return Event(T0 + timedelta(seconds=seconds), ip, "ssh_failed", user=user)


def test_brute_force_alerts_once_at_threshold() -> None:
    alerts = RuleEngine().run([failed_event(s) for s in range(0, 30, 3)])
    assert [a.rule for a in alerts] == ["brute_force"]


def test_failures_outside_window_do_not_add_up() -> None:
    assert RuleEngine().run([failed_event(s) for s in range(0, 500, 61)]) == []


def test_spraying_counts_distinct_users() -> None:
    events = [failed_event(i, user=u) for i, u in enumerate(["a", "b", "a", "c", "d"])]
    rules = [a.rule for a in RuleEngine(Config(max_failures=99)).run(events)]
    assert rules == ["spraying"]


def test_error_burst() -> None:
    events = [Event(T0 + timedelta(seconds=i), "198.51.100.77", "http", path="/x", status=404)
              for i in range(12)]
    assert [a.rule for a in RuleEngine().run(events)] == ["error_burst"]


def test_config_from_toml(tmp_path: Path) -> None:
    cfg = tmp_path / "c.toml"
    cfg.write_text("[brute_force]\nmax_failures = 3\n")
    config = Config.from_toml(cfg)
    assert config.max_failures == 3 and config.max_users == 4


def test_sample_logs_raise_expected_alerts() -> None:
    events = parse_file(ROOT / "sample_logs/auth.log", 2026)[0] + parse_file(ROOT / "sample_logs/access.log")[0]
    alerts = RuleEngine(Config.from_toml(ROOT / "iwatch.toml")).run(events)
    assert {(a.rule, a.ip) for a in alerts} == {
        ("brute_force", "203.0.113.7"), ("spraying", "203.0.113.7"), ("error_burst", "198.51.100.77"),
    }
