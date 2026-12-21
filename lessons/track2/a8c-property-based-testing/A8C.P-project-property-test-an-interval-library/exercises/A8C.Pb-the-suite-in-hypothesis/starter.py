import copy

from hypothesis import given, strategies as st


def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


@given(st.lists(st.tuples(st.integers(0, 20), st.integers(0, 20))))
def test_returns_a_list(intervals):
    assert isinstance(merge_intervals([sorted(p) for p in intervals]), list)
