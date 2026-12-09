def grep(path, word):
    try:
        with open(path, encoding="utf-8") as f:
            return [f"{n}: {l.rstrip()}" for n, l in enumerate(f, start=1) if word.lower() in l.lower()]
    except FileNotFoundError:
        return []
