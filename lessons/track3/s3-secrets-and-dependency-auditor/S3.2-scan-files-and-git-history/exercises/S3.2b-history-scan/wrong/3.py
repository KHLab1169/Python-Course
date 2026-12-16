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

# --- src/repo_auditor/history.py ---
"""Scan every commit's added lines, so deleted secrets are still found."""
import re
import subprocess
from pathlib import Path

from repo_auditor.rules import scan_line
from repo_auditor.scan import Finding

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def scan_history(repo: Path) -> list[Finding]:
    """Return one Finding per secret per commit that added it."""
    out = subprocess.run(
        ["git", "-C", str(repo), "log", "-p", "--unified=0", "--no-color", "--no-ext-diff",
         "--format=commit %H"],
        capture_output=True, text=True, errors="replace", check=True,
    ).stdout
    return parse_log(out)


def parse_log(text: str) -> list[Finding]:
    """The findings in the output of git log -p."""
    findings: list[Finding] = []
    commit: str | None = None
    file: str | None = None
    lineno = 0
    for raw in text.splitlines():
        if raw.startswith("commit "):
            commit = raw.split()[1]
        elif raw.startswith("+++ "):
            file = None if raw == "+++ /dev/null" else raw[6:]
        elif m := HUNK.match(raw):
            lineno = lineno or int(m.group(1))
        elif raw.startswith("+") and file:
            for rule, secret in scan_line(raw[1:]):
                findings.append(Finding(file, lineno, rule, secret, commit))
            lineno += 1
    return findings

# --- tests/test_history.py ---
import subprocess
from pathlib import Path

from repo_auditor.history import scan_history
from repo_auditor.scan import scan_tree
from conftest import git


def head(repo: Path) -> str:
    return subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()


def test_deleted_secret_is_still_found(repo: Path) -> None:
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "add app")
    leaked_in = head(repo)
    (repo / "app.py").write_text('import os\nTOKEN = os.environ["TOKEN"]\nprint("hello")\n')
    git(repo, "commit", "-qam", "move token to env")

    assert scan_tree(repo) == []                       # the working tree is clean now
    hits = scan_history(repo)
    assert [(f.commit, f.file, f.line, f.rule) for f in hits] == [
        (leaked_in, "app.py", 1, "github-token")
    ]
