import heapq
def top_n(scores, n):
    return [k for k, v in heapq.nlargest(n, scores.items(), key=lambda kv: kv[1])]
