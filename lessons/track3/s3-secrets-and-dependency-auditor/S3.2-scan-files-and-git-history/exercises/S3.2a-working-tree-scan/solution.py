# --- src/repo_auditor/__init__.py ---
"""Find leaked secrets and vulnerable dependencies in a repository."""

# --- src/repo_auditor/rules.py ---
"""Detection rules: known formats plus a high-entropy check (from S3.1)."""
import math
import re
from collections import Counter

PATTERNS: dict[str, re.Pattern[str]] = {
    "aws-access-key-id": re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"),
    "github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b"),
    "slack-token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,72}\b"),
    "stripe-secret-key": re.compile(r"\bsk_live_[A-Za-z0-9]{24,99}\b"),
    "private-key-block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "password-assignment": re.compile(
        r"""(?i)\b(?:password|passwd|pwd|secret)\s*[:=]\s*["']([^"'\s]{8,})["']"""
    ),
}
QUOTED = re.compile(r"""["']([A-Za-z0-9_\-+/=]{20,})["']""")
HEX = re.compile(r"[0-9a-fA-F]+")


def entropy(s: str) -> float:
    n = len(s)
    return -sum(c / n * math.log2(c / n) for c in Counter(s).values()) if n else 0.0


def looks_random(s: str) -> bool:
    if len(s) < 20:
        return False
    if HEX.fullmatch(s):
        return entropy(s) >= 3.0
    has_digit = any(ch.isdigit() for ch in s)
    return has_digit and any(ch.isalpha() for ch in s) and entropy(s) >= 4.3


def scan_line(line: str) -> list[tuple[str, str]]:
    """Return (rule, secret) pairs found in one line of text."""
    hits: list[tuple[str, str]] = []
    for rule, pattern in PATTERNS.items():
        for m in pattern.finditer(line):
            hits.append((rule, m.group(m.lastindex or 0)))
    known = {secret for _, secret in hits}
    for m in QUOTED.finditer(line):
        if m.group(1) not in known and looks_random(m.group(1)):
            hits.append(("high-entropy-string", m.group(1)))
    return hits

# --- src/repo_auditor/scan.py ---
"""Scan the working tree of a repository."""
import subprocess
from dataclasses import dataclass
from pathlib import Path

from repo_auditor.rules import scan_line


@dataclass(frozen=True)
class Finding:
    file: str
    line: int
    rule: str
    secret: str
    commit: str | None = None   # filled in by the history scan (S3.2b)

    @property
    def masked(self) -> str:
        return self.secret[:4] + "*" * max(0, len(self.secret) - 4)

    def __str__(self) -> str:
        where = f"{self.commit[:10]} " if self.commit else ""
        return f"{where}{self.file}:{self.line}: {self.rule} {self.masked}"


def list_files(root: Path) -> list[Path]:
    """Files git would track (respects .gitignore); falls back to a plain walk."""
    try:
        out = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, text=True, check=True,
        ).stdout
        return sorted(root / p for p in out.split("\0") if p)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return sorted(p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts)


def is_binary(path: Path) -> bool:
    with path.open("rb") as fh:
        return b"\0" in fh.read(1024)


def scan_file(path: Path, root: Path | None = None) -> list[Finding]:
    if not path.is_file() or is_binary(path):
        return []
    name = str(path.relative_to(root)) if root else str(path)
    findings = []
    with path.open(encoding="utf-8", errors="replace") as fh:
        for lineno, line in enumerate(fh, start=1):
            for rule, secret in scan_line(line):
                findings.append(Finding(name, lineno, rule, secret))
    return findings


def scan_tree(root: Path) -> list[Finding]:
    return [f for p in list_files(root) for f in scan_file(p, root)]

# --- tests/conftest.py ---
import subprocess
from pathlib import Path

import pytest

FAKE_GH = "ghp_" + "a1B2" * 9            # built from pieces: never a literal token
FAKE_AWS = "AKIA" + "IOSFODNN7EXAMPLE"


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    git(tmp_path, "init", "-q")
    git(tmp_path, "config", "user.email", "test@example.com")
    git(tmp_path, "config", "user.name", "Test")
    (tmp_path / ".gitignore").write_text("local.env\n")
    (tmp_path / "app.py").write_text(f'TOKEN = "{FAKE_GH}"\nprint("hello")\n')
    (tmp_path / "local.env").write_text(f"AWS={FAKE_AWS}\n")      # ignored by git
    (tmp_path / "logo.png").write_bytes(b"\x89PNG\0\0" + FAKE_AWS.encode())
    return tmp_path

# --- tests/test_scan.py ---
from pathlib import Path

from repo_auditor.scan import scan_tree
from conftest import FAKE_GH


def test_finds_secret_in_tracked_file(repo: Path) -> None:
    findings = scan_tree(repo)
    assert [(f.file, f.line, f.rule) for f in findings] == [("app.py", 1, "github-token")]
    assert findings[0].secret == FAKE_GH


def test_skips_ignored_and_binary_files(repo: Path) -> None:
    files = {f.file for f in scan_tree(repo)}
    assert "local.env" not in files and "logo.png" not in files


def test_output_is_masked(repo: Path) -> None:
    text = str(scan_tree(repo)[0])
    assert FAKE_GH not in text and text.startswith("app.py:1: github-token ghp_")