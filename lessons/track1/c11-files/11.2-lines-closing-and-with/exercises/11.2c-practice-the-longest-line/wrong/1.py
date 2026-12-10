def longest_line(path):
    best = None
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f):
            t = line.rstrip("\n")
            if best is None or len(t) > len(best[1]):
                best = (n, t)
    return best
