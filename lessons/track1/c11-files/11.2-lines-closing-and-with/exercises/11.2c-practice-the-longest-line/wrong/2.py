def longest_line(path):
    best = None
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            if best is None or len(line) >= len(best[1]):
                best = (n, line.rstrip("\n"))
    return best
