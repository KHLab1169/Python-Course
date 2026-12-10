def count_pairs_quadratic(items):
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1
    return steps

def count_with_set(items):
    seen, steps = set(), 0
    for x in items:
        steps += 1
        seen.add(x)
    return steps

for n in [10, 100, 1000]:
    data = list(range(n))
    print(f"n={n:>5}: nested loops {count_pairs_quadratic(data):>7} steps, one pass {count_with_set(data):>5} steps")