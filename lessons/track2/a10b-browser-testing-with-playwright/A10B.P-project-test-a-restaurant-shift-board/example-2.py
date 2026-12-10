from hypothesis import given, settings, strategies as st

def split_tips(cents, hours):
    all_hours = sum(hours)
    shares = [cents * h // all_hours for h in hours]
    for i in sorted(range(len(hours)), key=lambda i: -hours[i])[: cents - sum(shares)]:
        shares[i] += 1
    return shares

checked = 0

@settings(max_examples=300, database=None, derandomize=True)
@given(cents=st.integers(min_value=0, max_value=500_000),
       hours=st.lists(st.integers(min_value=1, max_value=40), min_size=1, max_size=12))
def test_never_loses_or_invents_a_cent(cents, hours):
    global checked
    shares = split_tips(cents, hours)
    checked += 1
    assert sum(shares) == cents
    assert all(s >= 0 for s in shares)
    assert max(shares) - min(shares) <= cents   # nobody gets more than the whole pot

test_never_loses_or_invents_a_cent()
print(f"{checked} generated nights checked: every split summed exactly")