import re
def level_counts(lines):
    counts = {}
    for line in lines:
        m = re.match(r"\[([A-Z]+)\]", line)
        if m:
            counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return counts
