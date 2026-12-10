import re
import tomllib

PYPROJECT = """
[project]
name = "demo"
dependencies = ["Requests==2.31.0", "python_dateutil>=2.8", "Jinja2[i18n]==3.1.2"]
"""

def normalise(name: str) -> str:
    """PEP 503: case-insensitive, and -, _ and . all mean the same thing."""
    return re.sub(r"[-_.]+", "-", name).lower()

data = tomllib.loads(PYPROJECT)
for spec in data["project"]["dependencies"]:
    name = re.match(r"[A-Za-z0-9][A-Za-z0-9._-]*", spec).group()
    pinned = "==" in spec
    print(f"{normalise(name):<16} {'pinned' if pinned else 'range':<7} {spec}")