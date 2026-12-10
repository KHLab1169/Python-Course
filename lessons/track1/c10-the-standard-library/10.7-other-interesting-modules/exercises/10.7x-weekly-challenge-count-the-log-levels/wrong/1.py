import re
def level_counts(lines):
    counts = {}
    for line in lines:
        m = re.search(r"\[([A-Z]+)\]", line)
        if m:
            counts[m.group(1)] = counts.get(m.group(1), 0) + 1
    return dict(sorted(counts.items()))
