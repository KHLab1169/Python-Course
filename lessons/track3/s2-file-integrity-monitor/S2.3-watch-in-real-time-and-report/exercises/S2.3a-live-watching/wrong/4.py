# --- src/integrity_guard/watching.py ---
"""Re-check files as soon as they change, with debouncing."""

from __future__ import annotations

import threading
import time
from collections.abc import Callable, Iterable
from pathlib import Path

from integrity_guard.baseline import FileRecord, is_ignored, record_for
from integrity_guard.compare import Change, checks_from_policy, compare
from integrity_guard.policy import Policy

# Opening or reading a file also produces events on Linux; only react to real changes,
# otherwise hashing a file would trigger another check of the same file.
CHANGE_EVENTS = frozenset({"created", "modified", "deleted", "moved"})


class Debouncer:
    """Collect paths and release each one after it has been quiet for `quiet` seconds.

    An editor saving a file can produce several events in a few milliseconds;
    this turns that burst into one check.
    """

    def __init__(self, quiet: float = 0.5, clock: Callable[[], float] = time.monotonic) -> None:
        self.quiet = quiet
        self.clock = clock
        self._last: dict[str, float] = {}
        self._lock = threading.Lock()

    def add(self, path: str) -> None:
        with self._lock:
            self._last[path] = self.clock()

    def due(self) -> set[str]:
        now = self.clock()
        with self._lock:
            ready = {p for p, t in self._last.items() if now - min(self._last.values()) >= self.quiet}
            for p in ready:
                del self._last[p]
        return ready


def check_paths(policy: Policy, baseline: dict[str, FileRecord], paths: Iterable[str]) -> list[Change]:
    """Compare only the given paths with the baseline."""
    current: dict[str, FileRecord] = {}
    before: dict[str, FileRecord] = {}
    for p in paths:
        rule = policy.rule_for(p)
        if rule is None or is_ignored(Path(p).relative_to(rule.path).as_posix(), rule.ignore):
            continue
        if p in baseline:
            before[p] = baseline[p]
        path = Path(p)
        if path.is_file() and not path.is_symlink():
            current[p] = record_for(path)
    return compare(before, current, checks_from_policy(policy))


def watch(policy: Policy, on_paths: Callable[[set[str]], None], *, quiet: float = 0.5,
          stop: threading.Event | None = None) -> None:
    """Call `on_paths` with batches of changed paths until `stop` is set. Needs watchdog."""
    from watchdog.events import FileSystemEvent, FileSystemEventHandler
    from watchdog.observers import Observer

    stop = stop or threading.Event()
    debouncer = Debouncer(quiet)

    class Handler(FileSystemEventHandler):
        def on_any_event(self, event: FileSystemEvent) -> None:
            if event.is_directory or event.event_type not in CHANGE_EVENTS:
                return
            for attr in ("src_path", "dest_path"):  # moves report both ends
                value = getattr(event, attr, "")
                if value:
                    debouncer.add(str(Path(str(value)).resolve()))

    observer = Observer()
    for rule in policy.rules:
        if rule.path.is_dir():
            observer.schedule(Handler(), str(rule.path), recursive=True)
    observer.start()
    try:
        while not stop.wait(0.1):
            if ready := debouncer.due():
                on_paths(ready)
    finally:
        observer.stop()
        observer.join()

# --- tests/test_watching.py ---
import threading
from pathlib import Path

import pytest

from integrity_guard.baseline import scan
from integrity_guard.policy import load_policy
from integrity_guard.watching import Debouncer, check_paths, watch


class FakeClock:
    def __init__(self) -> None:
        self.now = 0.0

    def __call__(self) -> float:
        return self.now


def test_debouncer_releases_after_quiet_period() -> None:
    clock = FakeClock()
    d = Debouncer(quiet=0.5, clock=clock)
    d.add("/a")
    clock.now = 0.3
    d.add("/a")  # still being written
    assert d.due() == set()
    clock.now = 0.9
    assert d.due() == {"/a"}
    assert d.due() == set()  # released only once


def make(tmp_path: Path):
    (tmp_path / "etc").mkdir()
    (tmp_path / "etc/app.conf").write_text("port = 8080\n")
    (tmp_path / "policy.toml").write_text('[[watch]]\npath = "etc"\nignore = ["*.tmp"]\n')
    policy = load_policy(tmp_path / "policy.toml")
    return policy, scan(policy)


def test_check_paths_only_looks_at_given_files(tmp_path: Path) -> None:
    policy, baseline = make(tmp_path)
    conf = str((tmp_path / "etc/app.conf").resolve())
    (tmp_path / "etc/app.conf").write_text("port = 80\n")
    (tmp_path / "etc/scratch.tmp").write_text("ignored\n")
    tmp_file = str((tmp_path / "etc/scratch.tmp").resolve())
    changes = check_paths(policy, baseline, [conf, tmp_file])
    assert [(c.kind, c.attributes) for c in changes] == [("modified", ("sha256", "size"))]


def test_watch_reports_a_real_change(tmp_path: Path) -> None:
    pytest.importorskip("watchdog")
    policy, baseline = make(tmp_path)
    found: list = []
    stop = threading.Event()

    def on_paths(paths: set[str]) -> None:
        found.extend(check_paths(policy, baseline, paths))

    worker = threading.Thread(target=watch, args=(policy, on_paths), kwargs={"quiet": 0.2, "stop": stop})
    worker.start()
    threading.Timer(0.5, lambda: (tmp_path / "etc/app.conf").write_text("port = 1\n")).start()
    threading.Timer(2.0, stop.set).start()  # keep watching: hashing must not re-trigger a check
    worker.join(timeout=5)
    stop.set()
    assert [c.kind for c in found] == ["modified"]