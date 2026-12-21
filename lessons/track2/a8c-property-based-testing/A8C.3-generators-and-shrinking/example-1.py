def shrink(xs, fails):
    current = list(xs)
    changed = True
    while changed:
        changed = False
        for i in range(len(current)):
            candidate = current[:i] + current[i + 1 :]
            if fails(candidate):
                current, changed = candidate, True
                break
        else:
            for i, x in enumerate(current):
                for smaller in (0, x // 2, x - 1 if x > 0 else x + 1):
                    if abs(smaller) < abs(x) and fails(current[:i] + [smaller] + current[i + 1 :]):
                        current[i], changed = smaller, True
                        break
                if changed:
                    break
    return current


def has_big_pair(xs):
    return any(a + b > 100 for a, b in zip(xs, xs[1:]))


noisy = [3, 17, 88, 2, 65, 40, 9, 71, 30]
print("failing input:", noisy)
print("shrunk to:   ", shrink(noisy, has_big_pair))
