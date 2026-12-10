def grep(path, word):
    out = []
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, start=1):
            if word in line:
                out.append(f"{n}: {line.rstrip()}")
    return out
