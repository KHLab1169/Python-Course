import random


def check_merge(merge):
    assert merge([[1, 3], [2, 4]]) == [[1, 4]]


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged
