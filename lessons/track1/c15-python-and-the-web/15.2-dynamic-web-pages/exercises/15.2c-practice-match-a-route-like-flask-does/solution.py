def match(route, path):
    """Captured values if path fits route, else None."""
    want = route.rstrip("/").split("/")
    got = path.rstrip("/").split("/")
    if len(want) != len(got):
        return None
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
