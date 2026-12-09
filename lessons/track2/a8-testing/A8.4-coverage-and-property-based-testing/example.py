# test_rle.py  -- run with: pytest -q test_rle.py
from hypothesis import given
from hypothesis import strategies as st


def encode(text):
    """Run-length encode: 'aaab' -> [('a', 3), ('b', 1)]."""
    runs = []
    for ch in text:
        if runs and runs[-1][0] == ch:
            runs[-1] = (ch, runs[-1][1] + 1)
        else:
            runs.append((ch, 1))
    return runs


def decode(runs):
    return "".join(ch * count for ch, count in runs)


def test_known_example():
    assert encode("aaab") == [("a", 3), ("b", 1)]


@given(st.text())
def test_round_trip(text):
    # Hypothesis tries hundreds of strings, including empty and unusual ones.
    assert decode(encode(text)) == text


@given(st.text(min_size=1))
def test_neighbouring_runs_differ(text):
    runs = encode(text)
    assert all(a[0] != b[0] for a, b in zip(runs, runs[1:]))