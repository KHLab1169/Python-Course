# --- src/repo_auditor/deps.py ---
import tomllib
from dataclasses import dataclass


@dataclass(frozen=True)
class Dependency:
    name: str
    version: str


def parse_requirements(text):
    """Return the pinned dependencies and the names without an exact version."""
    pinned = []
    for line in text.splitlines():
        name, version = line.split("==")
        pinned.append(Dependency(name, version))
    return pinned, []


def parse_pyproject(text):
    return [], []
