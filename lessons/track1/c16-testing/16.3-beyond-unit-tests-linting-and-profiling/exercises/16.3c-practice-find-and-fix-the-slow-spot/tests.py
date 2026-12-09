"""Hidden tests for exercise 16.3c, "Practice: Find and fix the slow spot".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Same answers as before')
def test_same_answers_as_before():
    assert shared_users(["cy", "ann", "bo"], ["bo", "dee", "cy"]) == ["bo", "cy"]
    assert shared_users(["a", "a", "b"], ["a", "a"]) == ["a"], "each user once"
    assert shared_users([], ["x"]) == [] and shared_users(["x"], []) == []


@case('No searching through lists')
def test_no_searching_through_lists():
    class CountingList(list):
        lookups = 0
        def __contains__(self, item):
            CountingList.lookups += len(self)  # what a search through a list costs
            return list.__contains__(self, item)
        def index(self, *a):
            CountingList.lookups += len(self)
            return list.index(self, *a)
        def count(self, *a):
            CountingList.lookups += len(self)
            return list.count(self, *a)
    today = CountingList(f"user{i}" for i in range(2000))
    yesterday = CountingList(f"user{i}" for i in range(1000, 3000))
    result = shared_users(today, yesterday)
    assert result == sorted(f"user{i}" for i in range(1000, 2000))
    assert CountingList.lookups < 10_000, f"your code searched lists {CountingList.lookups:,} item-steps deep; turn them into sets first"


@case('Fast on big inputs')
def test_fast_on_big_inputs():
    import time
    today = [f"u{i}" for i in range(100_000)]
    yesterday = [f"u{i}" for i in range(50_000, 150_000)]
    start = time.perf_counter()
    r = shared_users(today, yesterday)
    assert len(r) == 50_000 and r[0] == "u50000", "same result: sorted as text"
    assert time.perf_counter() - start < 5, "100,000 users each should take well under a second"
