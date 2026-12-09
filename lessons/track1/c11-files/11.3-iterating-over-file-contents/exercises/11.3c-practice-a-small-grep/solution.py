def grep(path, word):
    """Return 'n: line' for each line containing word, case-insensitively."""
    word = word.lower()
    matches = []
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            if word in line.lower():
                matches.append(f"{number}: {line.rstrip(chr(10))}")
    return matches
