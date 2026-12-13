from itertools import groupby


def runs(items):
    """[1, 1, 2, 2, 2, 3] -> [(1, 2), (2, 3), (3, 1)] as (value, length)."""
    return [(key, len(list(group))) for key, group in groupby(sorted(items))]


def run_lists(items):
    return [list(group) for _, group in groupby(items)]


if __name__ == "__main__":
    data = [1, 1, 2, 2, 2, 3]
    print(runs(data))
    print(run_lists(data))
    assert runs(data) == [(1, 2), (2, 3), (3, 1)]
    assert runs([1, 2, 1]) == [(1, 1), (2, 1), (1, 1)]
    assert runs("aaabcc") == [("a", 3), ("b", 1), ("c", 2)]
