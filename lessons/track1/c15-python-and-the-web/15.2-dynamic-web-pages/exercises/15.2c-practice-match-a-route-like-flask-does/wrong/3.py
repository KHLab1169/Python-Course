def match(route, path):
    want = route.rstrip("/").split("/")
    got = path.rstrip("/").split("/")
    if len(want) != len(got):
        return None
    found = {}
    for pattern, part in zip(want, got):
        if pattern.startswith("<") and pattern.endswith(">"):
            kind, _, name = pattern[1:-1].rpartition(":")
            found[name] = int(part) if kind == "int" else part
        elif pattern != part:
            return None
    return found
