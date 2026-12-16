# --- src/repo_auditor/rules.py ---
import re

PATTERNS = {"github-token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b")}


def scan_line(line):
    """Return (rule, secret) pairs found in one line of text."""
    return [(rule, m.group()) for rule, pattern in PATTERNS.items() for m in pattern.finditer(line)]
# --- src/repo_auditor/history.py ---
from repo_auditor.rules import scan_line


def parse_log(text):
    """The findings in the output of git log -p."""
    return []
