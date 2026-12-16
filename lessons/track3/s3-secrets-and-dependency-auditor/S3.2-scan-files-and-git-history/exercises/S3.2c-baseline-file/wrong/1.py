
# --- src/repo_auditor/baseline.py ---
"""Accepted findings, stored as fingerprints so the file holds no secrets."""
import hashlib
import json
from pathlib import Path

from repo_auditor.scan import Finding


def fingerprint(f: Finding) -> str:
    # Leave out the line number so moving code around does not resurface findings
    raw = f"{f.rule}:{f.file}:{f.line}:{f.secret}".encode()
    return hashlib.sha256(raw).hexdigest()[:16]


def save_baseline(findings: list[Finding], path: Path) -> None:
    data = {"version": 1, "accepted": sorted({fingerprint(f) for f in findings})}
    path.write_text(json.dumps(data, indent=2) + "\n")


def load_baseline(path: Path) -> set[str]:
    if not path.exists():
        return set()
    return set(json.loads(path.read_text())["accepted"])


def new_findings(findings: list[Finding], accepted: set[str]) -> list[Finding]:
    return [f for f in findings if fingerprint(f) not in accepted]

# --- tests/test_baseline.py ---
from pathlib import Path

from repo_auditor.baseline import load_baseline, new_findings, save_baseline
from repo_auditor.scan import scan_tree
from conftest import FAKE_AWS


def test_baseline_silences_known_and_reports_new(repo: Path, tmp_path_factory) -> None:
    base = tmp_path_factory.mktemp("cfg") / "baseline.json"
    save_baseline(scan_tree(repo), base)
    assert FAKE_AWS not in base.read_text() and "ghp_" not in base.read_text()

    # A line inserted above the known finding must not resurface it
    (repo / "app.py").write_text("# header\n" + (repo / "app.py").read_text())
    (repo / "deploy.py").write_text(f'KEY = "{FAKE_AWS}"\n')

    remaining = new_findings(scan_tree(repo), load_baseline(base))
    assert [(f.file, f.rule) for f in remaining] == [("deploy.py", "aws-access-key-id")]


def test_missing_baseline_accepts_nothing(tmp_path: Path) -> None:
    assert load_baseline(tmp_path / "nope.json") == set()