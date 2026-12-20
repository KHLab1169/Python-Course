def covered(intervals, low=0, high=10):
    points = [n / 2 for n in range(low * 2, high * 2 + 1)]
    return {p for p in points if any(a <= p <= b for a, b in intervals)}


separate = [[1, 2], [3, 4]]
merged = [[1, 4]]
whole = lambda intervals: {n for n in range(11) if any(a <= n <= b for a, b in intervals)}
print("whole numbers equal:", whole(separate) == whole(merged))
print("half-steps equal:   ", covered(separate) == covered(merged))
print("the difference:     ", sorted(covered(merged) - covered(separate)))
