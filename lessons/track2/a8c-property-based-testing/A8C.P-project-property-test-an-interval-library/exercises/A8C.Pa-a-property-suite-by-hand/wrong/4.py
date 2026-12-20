import copy
import random


def covered(intervals):
    """The half-steps from 0 to 20 that some interval covers."""
    return {n / 2 for n in range(0, 41, 2) if any(a <= n / 2 <= b for a, b in intervals)}


def check_merge(merge):
    """Raise AssertionError if merge(intervals) is ever wrong."""
    rng = random.Random(0)
    for _ in range(1000):
        intervals = [sorted([rng.randint(0, 20), rng.randint(0, 20)]) for _ in range(rng.randint(1, 8))]
        original = copy.deepcopy(intervals)
        got = [list(pair) for pair in merge(intervals)]
        assert intervals == original, f"merge changed its argument: {original} became {intervals}"
        assert all(a <= b for a, b in got), f"{original} gave {got}: an interval runs backwards"
        assert all(got[i][1] < got[i + 1][0] for i in range(len(got) - 1)), f"{original} gave {got}: not sorted, or neighbours overlap or touch"
        assert covered(got) == covered(original), f"{original} gave {got}: it doesn't cover the same points"
        again = [list(pair) for pair in merge(copy.deepcopy(got))]
        assert again == got, f"merging {got} again gave {again}"


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    check_merge(merge_intervals)
    print("merge_intervals passes")
