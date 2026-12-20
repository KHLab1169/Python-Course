"""Hidden tests for exercise A8C.1a, "Find a counterexample".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds a failing input')
def test_finds_a_failing_input():
    import random

    def gen(rng):
        return rng.randint(0, 100)

    got = find_counterexample(lambda n: n < 90, gen)
    assert got is not None and got >= 90, f"with prop n < 90 and numbers from 0 to 100, the counterexample should be a number of 90 or more, but find_counterexample returned {got!r}"


@case('Returns the first failure, from random.Random(seed)')
def test_returns_the_first_failure__from_random_random_seed():
    import random

    def gen(rng):
        return rng.randint(0, 100)

    rng = random.Random(9)
    draws = [gen(rng) for _ in range(200)]
    want = next(d for d in draws if d % 10 == 3)
    got = find_counterexample(lambda n: n % 10 != 3, gen, seed=9)
    assert got == want, f"with seed=9 the first failing draw is {want}, but find_counterexample returned {got!r}: make one random.Random(seed) and draw from it in order"


@case('None when the property always holds')
def test_none_when_the_property_always_holds():
    calls = []

    def gen(rng):
        calls.append(1)
        return rng.random()

    got = find_counterexample(lambda x: 0 <= x < 1, gen, runs=50)
    assert got is None, f"when every input passes, find_counterexample should return None, but it returned {got!r}"
    assert len(calls) == 50, f"runs=50 should draw 50 inputs, but gen was called {len(calls)} times"


@case('The same seed gives the same answer')
def test_the_same_seed_gives_the_same_answer():
    def gen(rng):
        return [rng.randint(0, 9) for _ in range(rng.randint(0, 5))]

    prop = lambda xs: len(set(xs)) == len(xs)
    first = find_counterexample(prop, gen, seed=3)
    second = find_counterexample(prop, gen, seed=3)
    other = [find_counterexample(prop, gen, seed=s) for s in range(4, 12)]
    assert first is not None and first == second, f"two runs with seed=3 should give the same counterexample, but gave {first!r} and {second!r}"
    assert any(o != first for o in other), "different seeds always gave the same counterexample: draw from random.Random(seed)"
