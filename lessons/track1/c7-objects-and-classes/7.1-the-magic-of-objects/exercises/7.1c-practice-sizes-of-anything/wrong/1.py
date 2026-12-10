def sizes(things):
    out = []
    for t in things:
        if type(t) in (str, list, dict):
            out.append(f"{type(t).__name__}: {len(t)}")
        else:
            out.append(f"{type(t).__name__}: ?")
    return out
