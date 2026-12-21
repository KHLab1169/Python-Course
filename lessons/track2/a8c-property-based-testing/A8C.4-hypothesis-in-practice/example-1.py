from hypothesis import assume, example, given, settings, strategies as st

tried = []


def average_speed(km, hours):
    return km / hours


@settings(max_examples=50)
@example(km=0, hours=1)
@given(km=st.integers(min_value=0, max_value=10_000), hours=st.integers(min_value=0, max_value=100))
def test_speed_is_never_negative(km, hours):
    assume(hours > 0)  # the property says nothing about zero hours
    tried.append((km, hours))
    assert average_speed(km, hours) >= 0


test_speed_is_never_negative()
print("first example tried:", tried[0])
print("every km >= 0:", all(km >= 0 for km, _ in tried), "| every hours > 0:", all(h > 0 for _, h in tried))
