import re

LEVEL = re.compile(r"^\[([A-Z]+)\]")


def level_counts(lines):
    """Count log lines by their [LEVEL] prefix."""
    counts = {}
    for line in lines:
        m = LEVEL.match(line)
        if m:
            level = m.group(1)
            counts[level] = counts.get(level, 0) + 1
    return dict(sorted(counts.items()))
