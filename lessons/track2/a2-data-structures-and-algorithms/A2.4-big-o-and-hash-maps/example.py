def has_dup_quadratic(items):
    checks = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            checks += 1
            if items[i] == items[j]:
                return True, checks
    return False, checks

def has_dup_linear(items):
    seen, checks = set(), 0
    for x in items:
        checks += 1
        if x in seen:
            return True, checks
        seen.add(x)
    return False, checks

print(f"{'n':>6}{'pairs checked':>15}{'set checks':>12}")
for n in (10, 100, 1000):
    data = list(range(n))
    print(f"{n:>6}{has_dup_quadratic(data)[1]:>15,}{has_dup_linear(data)[1]:>12,}")