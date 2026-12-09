import heapq
def top_n(scores, n):
    return sorted(scores, key=lambda k: -scores[k])[:n - 1]
