# test_properties.py  -- run with: pytest -q test_properties.py
import json

from hypothesis import given
from hypothesis import strategies as st

integers = st.lists(st.integers())


@given(integers)
def test_sorting_is_idempotent(xs):
    assert sorted(sorted(xs)) == sorted(xs)


@given(integers)
def test_sorted_is_ordered_and_keeps_every_item(xs):
    result = sorted(xs)
    assert all(a <= b for a, b in zip(result, result[1:]))
    assert sorted(result) == sorted(xs) and len(result) == len(xs)


@given(st.lists(st.text()))
def test_reversing_twice_is_identity(xs):
    assert list(reversed(list(reversed(xs)))) == xs


# Any JSON-shaped value: None, bools, ints, finite floats, strings,
# and lists or string-keyed dicts of those, nested.
json_values = st.recursive(
    st.none()
    | st.booleans()
    | st.integers()
    | st.floats(allow_nan=False, allow_infinity=False)
    | st.text(),
    lambda children: st.lists(children) | st.dictionaries(st.text(), children),
    max_leaves=20,
)


@given(json_values)
def test_json_round_trip(value):
    assert json.loads(json.dumps(value)) == value