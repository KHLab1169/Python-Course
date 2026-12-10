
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
    findings: list[Finding] = []
    commit: str | None = None
    file: str | None = None
    lineno = 0
    for raw in out.splitlines():
        if raw.startswith("commit "):
            commit = raw.split()[1]
        elif raw.startswith("+++ "):
            file = None if raw == "+++ /dev/null" else raw[6:]
        elif m := HUNK.match(raw):
            lineno = int(m.group(1))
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