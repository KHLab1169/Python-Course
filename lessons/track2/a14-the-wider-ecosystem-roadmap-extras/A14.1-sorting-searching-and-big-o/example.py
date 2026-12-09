import bisect, math

def linear_steps(items, target):
    for steps, x in enumerate(items, 1):
        if x == target:
            return steps
    return len(items)

def binary_steps(items, target):
    lo, hi, steps = 0, len(items), 0
    while lo < hi:
        steps += 1
        mid = (lo + hi) // 2
        if items[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return steps

for n in (1_000, 1_000_000):
    data = list(range(n))
    target = n - 1
    print(f"n={n:>9,}: linear {linear_steps(data, target):>9,} steps, binary {binary_steps(data, target):>2} steps, "
          f"log2(n) = {math.log2(n):.1f}")
print("bisect agrees:", bisect.bisect_left(data, 765_432))
print("sorting a million items costs about n*log2(n) =", f"{int(1_000_000 * math.log2(1_000_000)):,}", "comparisons")
