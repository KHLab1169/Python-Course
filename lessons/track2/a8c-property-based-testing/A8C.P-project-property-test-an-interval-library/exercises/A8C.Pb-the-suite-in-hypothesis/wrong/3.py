import copy

from hypothesis import given, strategies as st

INTERVALS = st.lists(st.tuples(st.integers(0, 20), st.integers(0, 20)).map(lambda pair: sorted(pair)), max_size=8)


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


def covered(intervals):
    return {n / 2 for n in range(41) if any(a <= n / 2 <= b for a, b in intervals)}


@given(INTERVALS)
def test_input_is_unchanged(intervals):
    original = copy.deepcopy(intervals)
    merge_intervals(intervals)
    assert intervals == original


@given(INTERVALS)
def test_sorted_and_separate(intervals):
    got = merge_intervals(copy.deepcopy(intervals))
    assert all(a <= b for a, b in got)
    assert all(got[i][1] <= got[i + 1][0] for i in range(len(got) - 1))


@given(INTERVALS)
def test_same_coverage(intervals):
    assert covered(merge_intervals(copy.deepcopy(intervals))) == covered(intervals)


@given(INTERVALS)
def test_idempotent(intervals):
    once = merge_intervals(copy.deepcopy(intervals))
    assert merge_intervals(copy.deepcopy(once)) == once
