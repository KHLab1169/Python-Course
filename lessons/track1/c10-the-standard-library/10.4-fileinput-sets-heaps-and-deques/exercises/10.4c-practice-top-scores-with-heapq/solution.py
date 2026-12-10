import heapq


def top_n(scores, n):
    """Return the names with the n highest scores, ties alphabetical."""
    best = heapq.nsmallest(n, scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [name for name, _ in best]
