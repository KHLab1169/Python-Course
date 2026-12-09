import re

PATTERN = re.compile(r"^(feat|fix|docs|test|refactor|perf|build|ci|chore|style|revert)(\([a-z0-9-]+\))?!?: \S")


def check(message):
    header = message.split("\n")[0]
    if not PATTERN.match(header):
        return "header must look like 'type(scope): summary', e.g. 'fix(api): handle empty body'"
    if len(header) > 72:
        return f"header is {len(header)} characters; keep it to 72"
    return None


# Git runs .git/hooks/commit-msg with the path of the message file; here we feed messages directly.
for message in ["fix(api): handle empty body", "Fixed stuff", "feat: " + "very long summary " * 5]:
    problem = check(message)
    print(f"{message[:40]!r:44} {'ok' if problem is None else 'REJECTED: ' + problem}")
# In the real hook: sys.exit(1) on a problem, so git refuses the commit and shows the message.
