import re

TYPES = ("feat", "fix", "docs", "test", "refactor", "chore", "perf", "ci")
SUBJECT = re.compile(r"^(?P<type>[a-z]+)(\((?P<scope>[a-z0-9-]+)\))?(?P<bang>!)?: (?P<text>.+)$")


def check_commit(message):
    """Return the problems with a commit message, in the order of the rules."""
    problems = []
    lines = message.rstrip("\n").split("\n")
    subject = lines[0]
    m = SUBJECT.match(subject)
    if not m:
        problems.append("subject must look like 'type(scope): summary'")
    elif m["type"] not in TYPES:
        problems.append(f"unknown type {m['type']!r}")
    if len(subject) > 72:
        problems.append(f"subject is {len(subject)} characters; keep it to 72")
    text = m["text"] if m else subject
    if text.endswith("."):
        problems.append("subject must not end with a full stop")
    if m and text[:1].isupper():
        problems.append("summary starts with a lower-case letter")
    if len(lines) > 1 and not lines[1].strip():
        problems.append("leave the second line blank")
    if m and m["bang"] and not any(l.startswith("BREAKING CHANGE: ") for l in lines[2:]):
        problems.append("a breaking change (!) needs a 'BREAKING CHANGE: ' line in the body")
    return problems
