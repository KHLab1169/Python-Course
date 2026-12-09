from hypothesis import given, settings, strategies as st

def split_bill(total_cents, people):
    share = total_cents // people
    return [share] * people                      # bug: loses the remainder

found = []

@settings(max_examples=200, database=None, derandomize=True)
@given(total=st.integers(min_value=0, max_value=1_000_000), people=st.integers(min_value=1, max_value=20))
def test_split_preserves_total(total, people):
    shares = split_bill(total, people)
    if sum(shares) != total:
        found.append((total, people))
    assert sum(shares) == total

try:
    test_split_preserves_total()
except AssertionError:
    print("property failed; minimal example:", found[-1])

def split_bill(total_cents, people):
    share, extra = divmod(total_cents, people)
    return [share + (i < extra) for i in range(people)]

test_split_preserves_total()
print("after the fix: 200 generated cases pass")