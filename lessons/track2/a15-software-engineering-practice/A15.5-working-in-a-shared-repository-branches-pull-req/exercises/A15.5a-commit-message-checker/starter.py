import re

TYPES = ("feat", "fix", "docs", "test", "refactor", "chore", "perf", "ci")


def check_commit(message):
    """Return the problems with a commit message, in the order of the rules."""
    return []
