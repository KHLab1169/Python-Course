import os
import re
import subprocess
from pathlib import Path

repo = Path("demo-repo")
repo.mkdir(exist_ok=True)
env = {**os.environ, "GIT_AUTHOR_NAME": "Ada", "GIT_AUTHOR_EMAIL": "ada@example.com",
       "GIT_COMMITTER_NAME": "Ada", "GIT_COMMITTER_EMAIL": "ada@example.com",
       "GIT_AUTHOR_DATE": "2026-11-20T10:00:00+00:00", "GIT_COMMITTER_DATE": "2026-11-20T10:00:00+00:00"}
def git(*args):
    return subprocess.run(["git", *args], cwd=repo, env=env, capture_output=True, text=True, check=True).stdout

git("init", "-q", "-b", "main")
(repo / "app.py").write_text('print("hello")\n')
git("add", ".")
git("commit", "-qm", "First commit")
(repo / "settings.py").write_text('DEBUG = False\nAWS_KEY = "AKIAQWERTYUIOPASDFGH"\n')
git("add", ".")
git("commit", "-qm", "Add settings")
(repo / "settings.py").write_text("DEBUG = False\nimport os\nAWS_KEY = os.environ['AWS_KEY']\n")
git("add", ".")
git("commit", "-qm", "Read key from environment")

AWS = re.compile(r"AKIA[0-9A-Z]{16}")
HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)")
commit = path = None
line_no = 0
messages = dict(line.split(" ", 1) for line in git("log", "--format=%h %s").splitlines())
for line in git("log", "--all", "-p", "--no-color", "--format=commit %h").splitlines():
    if line.startswith("commit "):
        commit = line.split()[1]
    elif line.startswith("+++ "):
        path = line[6:]
    elif m := HUNK.match(line):
        line_no = int(m[1]) - 1
    elif line.startswith("+"):
        line_no += 1
        if found := AWS.search(line):
            print(f"commit {commit} ({messages[commit]!r}) {path}:{line_no} aws-key {found[0][:4]}…")
    elif not line.startswith("-"):
        line_no += 1

print("current files clean:", not AWS.search((repo / "settings.py").read_text()))