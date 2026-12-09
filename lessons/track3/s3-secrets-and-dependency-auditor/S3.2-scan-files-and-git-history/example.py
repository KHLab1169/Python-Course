import re

HUNK = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@")

diff = """commit 3f2a9c1
+++ b/settings.py
@@ -10,0 +11,2 @@
+DEBUG = False
+API_TOKEN = "not-a-real-token"
@@ -40 +42 @@
-TIMEOUT = 5
+TIMEOUT = 10"""

file, lineno = None, 0
for line in diff.splitlines():
    if line.startswith("+++ "):
        file = line[6:]                      # drop the "+++ b/" prefix
    elif m := HUNK.match(line):
        lineno = int(m.group(1))             # first line number in the new file
    elif line.startswith("+"):
        print(f"{file}:{lineno}: {line[1:]}")
        lineno += 1                          # only added lines move forward