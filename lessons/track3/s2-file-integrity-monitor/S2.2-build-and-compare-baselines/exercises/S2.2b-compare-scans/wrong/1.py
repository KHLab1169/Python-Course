# --- src/integrity_guard/compare.py ---
"""Compare a fresh scan with the baseline."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from integrity_guard.baseline import FileRecord
from integrity_guard.policy import DEFAULT_CHECKS, Policy


@dataclass(frozen=True)
class Change:
    path: str
    kind: str  # added, removed or modified
    attributes: tuple[str, ...] = ()

    def describe(self) -> str:
        if self.kind == "modified":
            return f"modified ({', '.join(self.attributes)}): {self.path}"
        return f"{self.kind}: {self.path}"


ChecksFor = Callable[[str], frozenset[str]]


def checks_from_policy(policy: Policy) -> ChecksFor:
    """Look up which attributes to compare for a path, using its watch rule."""
    def checks_for(path: str) -> frozenset[str]:
        rule = policy.rule_for(path)
        return rule.checks if rule else DEFAULT_CHECKS
    return checks_for


def compare(baseline: dict[str, FileRecord], current: dict[str, FileRecord],
            checks_for: ChecksFor | None = None) -> list[Change]:
    """Return added, removed and modified files, sorted by path."""
    checks_for = checks_for or (lambda _path: DEFAULT_CHECKS)
    changes: list[Change] = []
    for path in sorted(baseline.keys() | current.keys()):
        old, new = baseline.get(path), current.get(path)
        if old is None:
            changes.append(Change(path, "added"))
        elif new is None:
            changes.append(Change(path, "removed"))
        else:
            differing = tuple(a for a in ("mode", "mtime", "sha256", "size") if getattr(old, a) != getattr(new, a))
            if differing:
                changes.append(Change(path, "modified", differing))
    return changes

# --- tests/test_compare.py ---
import os
from pathlib import Path

from integrity_guard.baseline import scan
from integrity_guard.compare import checks_from_policy, compare
from integrity_guard.policy import load_policy


def setup(tmp_path: Path, checks: str) -> Path:
    (tmp_path / "etc").mkdir()
    for name in ("a.conf", "b.conf", "c.conf"):
        (tmp_path / "etc" / name).write_text(f"{name}\n")
    policy = tmp_path / "policy.toml"
    policy.write_text(f'[[watch]]\npath = "etc"\nchecks = {checks}\n')
    return policy


def test_added_removed_modified(tmp_path: Path) -> None:
    policy = load_policy(setup(tmp_path, '["sha256", "size"]'))
    before = scan(policy)
    (tmp_path / "etc/a.conf").write_text("changed!\n")
    (tmp_path / "etc/b.conf").unlink()
    (tmp_path / "etc/new.conf").write_text("hello\n")
    changes = compare(before, scan(policy), checks_from_policy(policy))
    summary = [(Path(c.path).name, c.kind, c.attributes) for c in changes]
    assert summary == [
        ("a.conf", "modified", ("sha256", "size")),
        ("b.conf", "removed", ()),
        ("new.conf", "added", ()),
    ]


def test_permission_change_only_when_checked(tmp_path: Path) -> None:
    policy_file = setup(tmp_path, '["sha256", "mode"]')
    policy = load_policy(policy_file)
    before = scan(policy)
    os.chmod(tmp_path / "etc/c.conf", 0o777)
    changes = compare(before, scan(policy), checks_from_policy(policy))
    assert [c.attributes for c in changes] == [("mode",)]
    policy_file.write_text('[[watch]]\npath = "etc"\nchecks = ["sha256"]\n')
    relaxed = load_policy(policy_file)
    assert compare(before, scan(relaxed), checks_from_policy(relaxed)) == []