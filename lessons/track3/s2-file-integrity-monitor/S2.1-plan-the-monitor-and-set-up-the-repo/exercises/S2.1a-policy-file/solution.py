# --- policy.toml ---
# What integrity-guard protects. Paths are relative to this file.
baseline = "baseline.json"

[[watch]]
path = "sample_protected/etc"
priority = "high"
checks = ["sha256", "size", "mode", "uid"]
ignore = ["*.swp", "*.tmp"]

[[watch]]
path = "sample_protected/www"
priority = "normal"
checks = ["sha256", "size"]
ignore = ["cache/*"]

# --- src/integrity_guard/policy.py ---
"""Load and validate the protection policy."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path

VALID_CHECKS = frozenset({"sha256", "size", "mode", "mtime", "uid"})
DEFAULT_CHECKS = frozenset({"sha256", "size", "mode"})
PRIORITIES = ("high", "normal")


class PolicyError(ValueError):
    """The policy file is missing something or has a bad value."""


@dataclass(frozen=True)
class WatchRule:
    path: Path
    priority: str = "normal"
    checks: frozenset[str] = DEFAULT_CHECKS
    ignore: tuple[str, ...] = ()


@dataclass(frozen=True)
class Policy:
    rules: tuple[WatchRule, ...]
    baseline: Path

    def rule_for(self, file_path: Path | str) -> WatchRule | None:
        """Return the most specific rule whose folder contains `file_path`."""
        target = Path(file_path).resolve()
        matches = [r for r in self.rules if target.is_relative_to(r.path)]
        return max(matches, key=lambda r: len(r.path.parts), default=None)


def load_policy(path: Path | str) -> Policy:
    """Read a TOML policy. Relative paths are resolved from the policy's own folder."""
    path = Path(path)
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise PolicyError(f"cannot read policy {path}: {exc}") from exc
    base = path.resolve().parent
    entries = data.get("watch", [])
    if not entries:
        raise PolicyError("policy needs at least one [[watch]] entry")
    rules = []
    for i, entry in enumerate(entries, start=1):
        if "path" not in entry:
            raise PolicyError(f"watch entry {i} has no path")
        checks = frozenset(entry.get("checks", DEFAULT_CHECKS))
        if unknown := checks - VALID_CHECKS:
            raise PolicyError(f"watch entry {i}: unknown checks {sorted(unknown)}")
        priority = entry.get("priority", "normal")
        if priority not in PRIORITIES:
            raise PolicyError(f"watch entry {i}: priority must be one of {PRIORITIES}")
        rules.append(WatchRule((base / entry["path"]).resolve(), priority, checks,
                               tuple(entry.get("ignore", ()))))
    return Policy(tuple(rules), (base / data.get("baseline", "baseline.json")).resolve())

# --- tests/test_policy.py ---
from pathlib import Path

import pytest

from integrity_guard.policy import PolicyError, load_policy


def write(tmp_path: Path, text: str) -> Path:
    policy = tmp_path / "policy.toml"
    policy.write_text(text)
    return policy


def test_loads_and_resolves_paths(tmp_path: Path) -> None:
    policy = load_policy(write(tmp_path, '[[watch]]\npath = "etc"\npriority = "high"\n'))
    rule = policy.rules[0]
    assert rule.path == (tmp_path / "etc").resolve()
    assert rule.priority == "high" and "sha256" in rule.checks
    assert policy.baseline == (tmp_path / "baseline.json").resolve()


def test_rule_for_picks_most_specific(tmp_path: Path) -> None:
    text = '[[watch]]\npath = "srv"\n\n[[watch]]\npath = "srv/keys"\npriority = "high"\n'
    policy = load_policy(write(tmp_path, text))
    assert policy.rule_for(tmp_path / "srv/keys/id.pub").priority == "high"  # type: ignore[union-attr]
    assert policy.rule_for(tmp_path / "srv/site/index.html").priority == "normal"  # type: ignore[union-attr]
    assert policy.rule_for(tmp_path / "elsewhere.txt") is None


@pytest.mark.parametrize("text, message", [
    ("", "at least one"),
    ('[[watch]]\npriority = "high"\n', "no path"),
    ('[[watch]]\npath = "x"\nchecks = ["md5"]\n', "unknown checks"),
    ('[[watch]]\npath = "x"\npriority = "urgent"\n', "priority"),
])
def test_bad_policies_explain_themselves(tmp_path: Path, text: str, message: str) -> None:
    with pytest.raises(PolicyError, match=message):
        load_policy(write(tmp_path, text))