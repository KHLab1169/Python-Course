import fnmatch
import tomllib
from pathlib import PurePosixPath

POLICY = """
baseline = "baseline.json"

[[watch]]
path = "/etc/ssh"
recursive = true
exclude = ["*.bak", "moduli"]

[[watch]]
path = "/home/noor/.ssh/authorized_keys"

[[watch]]
path = "/srv/app"
recursive = true
exclude = ["__pycache__/*", "*.pyc", "logs/*"]
"""

policy = tomllib.loads(POLICY)
for entry in policy["watch"]:
    entry.setdefault("recursive", False)
    entry.setdefault("exclude", [])
print(len(policy["watch"]), "watched paths; baseline at", policy["baseline"])

def excluded(path, root, patterns):
    rel = PurePosixPath(path).relative_to(root).as_posix()
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(PurePosixPath(rel).name, p) for p in patterns)

app = policy["watch"][2]
for p in ["/srv/app/main.py", "/srv/app/__pycache__/main.cpython-312.pyc", "/srv/app/logs/today.log", "/srv/app/config/settings.toml"]:
    print(f"{p:45} {'excluded' if excluded(p, app['path'], app['exclude']) else 'watched'}")