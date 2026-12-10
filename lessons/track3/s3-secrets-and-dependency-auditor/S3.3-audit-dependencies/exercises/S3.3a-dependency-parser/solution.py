
# --- src/repo_auditor/deps.py ---
"""Read pinned dependencies from requirements.txt and pyproject.toml."""
import re
import tomllib
from dataclasses import dataclass
from pathlib import Path

PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)(?:\[[^\]]*\])?\s*==\s*([^\s;,]+)\s*$")
NAME = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)")


@dataclass(frozen=True)
class Dependency:
    name: str
    version: str


def normalise(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def parse_spec(spec: str) -> tuple[Dependency | None, str | None]:
    """Return (pinned dependency, None) or (None, unpinned name)."""
    spec = spec.split(";", 1)[0].strip()          # drop environment markers
    if m := PIN.match(spec):
        return Dependency(normalise(m.group(1)), m.group(2)), None
    if m := NAME.match(spec):
        return None, normalise(m.group(1))
    return None, None


def parse_requirements(text: str) -> tuple[list[Dependency], list[str]]:
    pinned, unpinned = [], []
    for line in text.splitlines():
        line = line.split(" #", 1)[0].strip()
        if not line or line.startswith(("#", "-")):  # comments, -r, -e, --hash options
            continue
        dep, loose = parse_spec(line)
        if dep:
            pinned.append(dep)
        elif loose:
            unpinned.append(loose)
    return pinned, unpinned


def parse_pyproject(text: str) -> tuple[list[Dependency], list[str]]:
    project = tomllib.loads(text).get("project", {})
    specs = list(project.get("dependencies", []))
    for extra in project.get("optional-dependencies", {}).values():
        specs.extend(extra)
    pinned, unpinned = [], []
    for spec in specs:
        dep, loose = parse_spec(spec)
        if dep:
            pinned.append(dep)
        elif loose:
            unpinned.append(loose)
    return pinned, unpinned


def find_dependencies(root: Path) -> tuple[list[Dependency], list[str]]:
    pinned: list[Dependency] = []
    unpinned: list[str] = []
    for name, parser in (("requirements.txt", parse_requirements), ("pyproject.toml", parse_pyproject)):
        path = root / name
        if path.exists():
            p, u = parser(path.read_text())
            pinned += p
            unpinned += u
    return sorted(set(pinned), key=lambda d: d.name), sorted(set(unpinned))

# --- tests/test_deps.py ---
from repo_auditor.deps import Dependency, parse_pyproject, parse_requirements

REQS = """
# web
Flask==2.0.1
Jinja2[i18n]==3.1.2 ; python_version >= "3.8"
requests>=2.31        # range, not pinned
-r dev-requirements.txt
--hash=sha256:abc
"""

PYPROJECT = """
[project]
dependencies = ["PyYAML==5.3.1", "rich"]
[project.optional-dependencies]
dev = ["pytest==8.0.0"]
"""


def test_requirements() -> None:
    pinned, unpinned = parse_requirements(REQS)
    assert pinned == [Dependency("flask", "2.0.1"), Dependency("jinja2", "3.1.2")]
    assert unpinned == ["requests"]


def test_pyproject() -> None:
    pinned, unpinned = parse_pyproject(PYPROJECT)
    assert pinned == [Dependency("pyyaml", "5.3.1"), Dependency("pytest", "8.0.0")]
    assert unpinned == ["rich"]