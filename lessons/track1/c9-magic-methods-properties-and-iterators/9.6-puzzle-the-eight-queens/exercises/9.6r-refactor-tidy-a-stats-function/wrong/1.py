def stats(pairs):
    total = 0
    for pair in pairs:
        total += pair[1]
    best = pairs[0]
    for pair in pairs:
        if pair[1] > best[1]:
            best = pair
    name = best[0]
    score = best[1]
    return name, score, total, round(total / len(pairs), 1)
