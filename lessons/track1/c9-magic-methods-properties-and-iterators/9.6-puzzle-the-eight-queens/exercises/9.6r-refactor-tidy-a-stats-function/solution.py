def stats(pairs):
    total = sum(score for _, score in pairs)
    name, score = max(pairs, key=lambda pair: pair[1])
    return name, score, total, round(total / len(pairs), 1)
