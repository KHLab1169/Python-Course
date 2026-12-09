def longest_line(path):
    """Return (line_number, text) of the longest line, or None for an empty file."""
    best = None
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            text = line.rstrip("\n")
            if best is None or len(text) > len(best[1]):
                best = (number, text)
    return best
