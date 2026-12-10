def count_solutions(n):
    import itertools
    return sum(1 for p in itertools.permutations(range(n)))
