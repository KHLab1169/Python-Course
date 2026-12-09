# --- src/integrity_guard/cli.py ---
"""Command-line entry point: init, check and watch."""

import argparse
import contextlib
import os
from pathlib import Path

from integrity_guard import __version__
from integrity_guard.baseline import scan
from integrity_guard.compare import Change, checks_from_policy, compare
from integrity_guard.policy import Policy, PolicyError, load_policy
from integrity_guard.report import high_priority, render_markdown, send_webhook
from integrity_guard.signing import BaselineTampered, MissingKey, get_key, load_signed_baseline, save_signed_baseline

CLEAN, CHANGED, ERROR = 0, 1, 2


def cmd_init(policy: Policy, args: argparse.Namespace) -> int:
    records = scan(policy)
    save_signed_baseline(records, policy.baseline, get_key())
    print(f"Baseline saved: {len(records)} files -> {policy.baseline}")
    return CLEAN


def alert(policy: Policy, changes: list[Change], webhook: str | None) -> None:
    urgent = high_priority(changes, policy)
    if webhook and urgent:
        send_webhook(webhook, urgent)


def cmd_check(policy: Policy, args: argparse.Namespace) -> int:
    baseline = load_signed_baseline(policy.baseline, get_key())
    changes = compare(baseline, scan(policy), checks_from_policy(policy))
    for change in changes:
        print(change.describe())
    print(f"{len(changes)} change(s) in {len(baseline)} baseline files")
    if args.report:
        args.report.write_text(render_markdown(changes), encoding="utf-8")
    alert(policy, changes, args.webhook)
    return CHANGED if changes else CLEAN


def cmd_watch(policy: Policy, args: argparse.Namespace) -> int:
    from integrity_guard.watching import check_paths, watch

    baseline = load_signed_baseline(policy.baseline, get_key())

    def on_paths(paths: set[str]) -> None:
        changes = check_paths(policy, baseline, paths)
        for change in changes:
            print(change.describe(), flush=True)
        alert(policy, changes, args.webhook)

    print("Watching for changes (Ctrl+C to stop)")
    with contextlib.suppress(KeyboardInterrupt):
        watch(policy, on_paths)
    return CLEAN


def main(argv: list[str] | None = None) -> int:
    """Run the command line. Exit codes: 0 clean, 1 changes found, 2 error."""
    parser = argparse.ArgumentParser(prog="integrity-guard",
                                     description="Detect unexpected changes to important files.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--policy", type=Path, default=Path("policy.toml"))
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("init", help="record a new signed baseline")
    check = sub.add_parser("check", help="compare files with the baseline")
    check.add_argument("--report", type=Path, help="also write a Markdown report here")
    check.add_argument("--webhook", default=os.environ.get("INTEGRITY_GUARD_WEBHOOK"))
    watch = sub.add_parser("watch", help="check files as soon as they change")
    watch.add_argument("--webhook", default=os.environ.get("INTEGRITY_GUARD_WEBHOOK"))
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return CLEAN
    commands = {"init": cmd_init, "check": cmd_check, "watch": cmd_watch}
    try:
        return commands[args.command](load_policy(args.policy), args)
    except (PolicyError, MissingKey, BaselineTampered, FileNotFoundError) as exc:
        print(f"error: {exc}")
        return ERROR


if __name__ == "__main__":
    raise SystemExit(main())

# --- tests/test_cli.py ---
import json
import shutil
from pathlib import Path

import pytest

from integrity_guard.cli import main

ROOT = Path(__file__).parent.parent


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A copy of the sample policy and files, with a signing key set."""
    shutil.copytree(ROOT / "sample_protected", tmp_path / "sample_protected")
    shutil.copy(ROOT / "policy.toml", tmp_path / "policy.toml")
    monkeypatch.setenv("INTEGRITY_GUARD_KEY", "test-key-0123456789")
    monkeypatch.delenv("INTEGRITY_GUARD_WEBHOOK", raising=False)
    return tmp_path


def run(project: Path, *args: str) -> int:
    return main(["--policy", str(project / "policy.toml"), *args])


def test_init_then_clean_check(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run(project, "init") == 0
    assert run(project, "check") == 0
    assert "0 change(s) in 3 baseline files" in capsys.readouterr().out  # cache/ is ignored


def test_change_is_reported_with_markdown(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run(project, "init")
    (project / "sample_protected/etc/app.conf").write_text("[server]\nport = 22\n")
    (project / "sample_protected/www/cache/page.html").write_text("ignored\n")
    report = project / "report.md"
    assert run(project, "check", "--report", str(report)) == 1
    out = capsys.readouterr().out
    assert "modified (sha256, size): " in out and "app.conf" in out
    assert "1 modified." in report.read_text()


def test_tampered_baseline_is_an_error(project: Path, capsys: pytest.CaptureFixture[str]) -> None:
    run(project, "init")
    baseline = project / "baseline.json"
    doc = json.loads(baseline.read_text())
    doc["payload"]["files"].popitem()  # an intruder hides a file from the baseline
    baseline.write_text(json.dumps(doc))
    assert run(project, "check") == 2
    assert "signature check failed" in capsys.readouterr().out


def test_missing_key_is_an_error(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("INTEGRITY_GUARD_KEY")
    assert run(project, "init") == 2

# --- .github/workflows/ci.yml ---
name: ci
on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest]
        python-version: ["3.12", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install
        run: pip install -e ".[watch]" pytest ruff mypy
      - name: Lint
        run: ruff check src tests
      - name: Type check
        run: mypy src
      - name: Test
        run: pytest -q