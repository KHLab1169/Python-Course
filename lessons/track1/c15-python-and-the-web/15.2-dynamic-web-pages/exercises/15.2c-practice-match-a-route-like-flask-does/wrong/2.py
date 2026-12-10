def match(route, path):
    want = route.rstrip("/").split("/")
    got = path.rstrip("/").split("/")
    found = {}
    for pattern, part in zip(want, got):
        if pattern.startswith("<") and pattern.endswith(">"):
            kind, _, name = pattern[1:-1].rpartition(":")
            if not part or (kind == "int" and not part.isdigit()):
                return None
            found[name] = int(part) if kind == "int" else part
        elif pattern != part:
            return None
    return found
