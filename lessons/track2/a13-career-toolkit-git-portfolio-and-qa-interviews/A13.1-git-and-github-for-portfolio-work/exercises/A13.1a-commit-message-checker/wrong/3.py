import re

TYPES = {"feat", "fix", "docs", "test", "refactor", "perf", "build", "ci", "chore", "style", "revert"}
HEADER = re.compile(r"^(?P<type>[a-z]+)(?:\((?P<scope>[a-z0-9-]+)\))?(?P<bang>!)?: (?P<summary>\S.*)$")


def check_commit(message):
    """Return the problems with a commit message, as codes in a fixed order ([] when it is fine)."""
    if not message.strip():
        return ["empty"]
    lines = message.split("\n")
    header = lines[0]
    match = HEADER.match(header)
    if not match:
        return ["format"]
    problems = []
    if match["type"] not in TYPES:
        problems.append("type")
    if len(header) >= 72:
        problems.append("length")
    summary = match["summary"]
    if summary.endswith("."):
        problems.append("period")
    if summary[0].isupper():
        problems.append("case")
    if len(lines) > 1 and lines[1].strip():
        problems.append("blank-line")
    return problems


if __name__ == "__main__":
    for msg in ["feat(api): add shift endpoint", "Fix: Correct rounding.", "fix: Correct rounding.", "wip"]:
        print(repr(msg), check_commit(msg))
