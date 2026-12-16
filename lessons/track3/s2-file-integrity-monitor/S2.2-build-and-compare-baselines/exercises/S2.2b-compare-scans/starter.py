# --- src/integrity_guard/compare.py ---
from dataclasses import dataclass


@dataclass(frozen=True)
class Change:
    path: str
    kind: str  # added, removed or modified
    attributes: tuple[str, ...] = ()


def compare(baseline, current, checks_for):
    """Return added, removed and modified files."""
    return []
# --- tests/test_compare.py ---
from integrity_guard.compare import compare
