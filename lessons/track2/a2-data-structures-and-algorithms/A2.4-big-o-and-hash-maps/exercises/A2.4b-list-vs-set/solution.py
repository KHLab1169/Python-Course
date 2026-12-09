import timeit


def per_lookup(container, target, reps):
    return timeit.timeit(lambda: target in container, number=reps) / reps


if __name__ == "__main__":
    reps = 100
    print(f"{'n':>10}{'list (us)':>14}{'set (us)':>12}{'ratio':>10}")
    for n in (10, 10_000, 1_000_000):
        as_list = list(range(n))
        as_set = set(as_list)
        target = n - 1                 # last element: worst case for the list
        t_list = per_lookup(as_list, target, reps) * 1e6
        t_set = per_lookup(as_set, target, reps) * 1e6
        print(f"{n:>10,}{t_list:>14.3f}{t_set:>12.3f}{t_list / t_set:>10.0f}x")