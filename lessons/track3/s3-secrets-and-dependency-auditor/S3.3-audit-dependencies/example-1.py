import re
import tomllib

PYPROJECT = """
[project]
name = "demo"
dependencies = ["Requests>=2.28", "python_dateutil>=2.8", "Jinja2[i18n]~=3.1"]
"""
FREEZE = """certifi==2026.10.23
Jinja2==3.1.2
MarkupSafe==2.1.3
python-dateutil==2.9.0.post0
Requests==2.31.0
six==1.16.0
"""

def normalise(name):
    return re.sub(r"[-_.]+", "-", name).lower()

declared = {}
for spec in tomllib.loads(PYPROJECT)["project"]["dependencies"]:
    m = re.match(r"([A-Za-z0-9._-]+)(\[[^\]]*\])?\s*(.*)", spec)
    declared[normalise(m[1])] = m[3]

pinned = {normalise(n): v for n, v in (line.split("==") for line in FREEZE.split())}
for name, version in sorted(pinned.items()):
    note = f"declared {declared[name]}" if name in declared else "transitive"
    print(f"{name:16} {version:14} ({note})")