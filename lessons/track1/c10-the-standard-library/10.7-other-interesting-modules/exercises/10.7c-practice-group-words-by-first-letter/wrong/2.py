from collections import defaultdict
def group_by_letter(words):
    g = defaultdict(list)
    for w in words:
        if w:
            g[w[0].lower()].append(w)
    return g
