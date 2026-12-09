# --- tests/test_end_to_end.py ---
"""Replay an attack into a copy of the sample logs and check the whole pipeline."""

import shutil
from datetime import datetime, timedelta
from pathlib import Path

import pytest

from intrusion_watch.cli import main

ROOT = Path(__file__).parent.parent


@pytest.fixture
def logs(tmp_path: Path) -> Path:
    """A fresh copy of the sample logs for each test."""
    shutil.copytree(ROOT / "sample_logs", tmp_path / "logs")
    shutil.copy(ROOT / "iwatch.toml", tmp_path / "iwatch.toml")
    return tmp_path


def replay_attack(auth_log: Path, ip: str, attempts: int, user: str | None = None) -> None:
    """Append `attempts` failed logins, one every two seconds.

    Each attempt uses a new username unless `user` is given.
    """
    start = datetime(2026, 11, 3, 22, 0, 0)
    with auth_log.open("a") as f:
        for i in range(attempts):
            when = start + timedelta(seconds=2 * i)
            f.write(f"{when:%b} {when.day:>2} {when:%H:%M:%S} web1 sshd[9{i:03}]: "
                    f"Failed password for invalid user {user or f'user{i}'} from {ip} port {40000 + i} ssh2\n")


def run_report(base: Path, capsys: pytest.CaptureFixture[str]) -> tuple[int, str]:
    code = main(["report", str(base / "logs/auth.log"), str(base / "logs/access.log"),
                 "--config", str(base / "iwatch.toml"), "--year", "2026"])
    return code, capsys.readouterr().out


def test_replayed_attack_is_top_offender(logs: Path, capsys: pytest.CaptureFixture[str]) -> None:
    replay_attack(logs / "logs/auth.log", "203.0.113.99", attempts=30)
    code, out = run_report(logs, capsys)
    assert code == 1
    assert "203.0.113.99" in out
    assert "58 events" in out  # 28 sample events + 30 replayed


@pytest.mark.parametrize("attempts, flagged", [(4, False), (5, True)])
def test_threshold_boundary(logs: Path, capsys: pytest.CaptureFixture[str],
                            attempts: int, flagged: bool) -> None:
    replay_attack(logs / "logs/auth.log", "203.0.113.50", attempts, user="root")
    _, out = run_report(logs, capsys)
    assert ("203.0.113.50" in out) is flagged


def test_garbage_file_is_handled(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    junk = tmp_path / "junk.log"
    junk.write_bytes(b"\xff\xfe not a log\n\x00\x01\n")
    assert main(["report", str(junk)]) == 0
    assert "2 lines skipped" in capsys.readouterr().out

# --- .github/workflows/ci.yml ---
name: ci
on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.12", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install
        run: pip install -e . pytest ruff mypy
      - name: Lint
        run: ruff check src tests
      - name: Type check
        run: mypy src
      - name: Test
        run: pytest -q