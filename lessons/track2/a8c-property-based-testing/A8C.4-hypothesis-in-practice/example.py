from hypothesis import given, strategies as st

tried = []


def mean(xs):
    return sum(xs) / len(xs)


@given(st.lists(st.integers()))
def test_mean_is_between_min_and_max(xs):
    tried.append(xs)
    average = mean(xs)
    assert min(xs) <= average <= max(xs)


try:
    test_mean_is_between_min_and_max()
except ZeroDivisionError:
    print("Hypothesis found a counterexample: ZeroDivisionError")
    print("the input it reports, after shrinking:", tried[-1])
