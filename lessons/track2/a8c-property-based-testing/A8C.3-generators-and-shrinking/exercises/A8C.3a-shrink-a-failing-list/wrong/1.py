def shrink_list(xs, fails):
    current = list(xs)
    changed = True
    while changed:
        changed = False
        for i in range(len(current)):
            candidate = current[:i] + current[i + 1 :]
            if fails(candidate):
                current, changed = candidate, True
                break
    return current
