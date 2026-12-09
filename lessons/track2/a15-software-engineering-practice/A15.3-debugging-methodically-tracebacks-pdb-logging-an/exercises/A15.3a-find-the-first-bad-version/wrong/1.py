def first_bad(versions, is_bad):
    for v in versions:
        if is_bad(v):
            return v
    return None
