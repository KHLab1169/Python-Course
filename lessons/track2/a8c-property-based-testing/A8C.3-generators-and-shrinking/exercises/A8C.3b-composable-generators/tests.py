"""Hidden tests for exercise A8C.3b, "Composable generators".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('integers stays in range and hits both edges')
def test_integers_stays_in_range_and_hits_both_edges():
    import random

    rng = random.Random(1)
    values = [integers(-10**6, 10**6)(rng) for _ in range(300)]
    assert all(-10**6 <= v <= 10**6 for v in values), f"integers(-10**6, 10**6) went out of range: {[v for v in values if not -10**6 <= v <= 10**6][:3]}"
    assert -10**6 in values and 10**6 in values, "in 300 draws from integers(-10**6, 10**6), the exact edges never came up: return lo or hi about one time in ten"
    small = {integers(2, 4)(rng) for _ in range(100)}
    assert small == {2, 3, 4}, f"integers(2, 4) should give 2, 3 and 4, but gave {sorted(small)}"


@case('lists has every size from 0 to max_size')
def test_lists_has_every_size_from_0_to_max_size():
    import random

    rng = random.Random(2)
    gen = lists(integers(0, 9), 4)
    drawn = [gen(rng) for _ in range(300)]
    sizes = {len(xs) for xs in drawn}
    assert sizes == {0, 1, 2, 3, 4}, f"lists(..., 4) should give sizes 0 to 4, but gave sizes {sorted(sizes)}"
    assert all(0 <= v <= 9 for xs in drawn for v in xs), "lists(integers(0, 9), 4) gave items outside 0..9: draw each item from element"


@case('one_of uses every generator')
def test_one_of_uses_every_generator():
    import random

    rng = random.Random(3)
    gen = one_of(integers(0, 0), integers(5, 5), lists(integers(1, 1), 1))
    seen = {repr(gen(rng)) for _ in range(100)}
    assert {"0", "5"} <= seen and any(s.startswith("[") for s in seen), f"one_of should draw from each of its generators, but gave only {sorted(seen)}"


@case('The same seed gives the same values, even nested')
def test_the_same_seed_gives_the_same_values__even_nested():
    import random

    gen = lists(one_of(integers(-3, 3), lists(integers(0, 9), 3)), 5)
    first = [gen(random.Random(seed)) for seed in range(20)]
    again = [gen(random.Random(seed)) for seed in range(20)]
    assert first == again, "the same seeds gave different values: draw every choice from the rng you're given, not from the random module"
    assert len({repr(x) for x in first}) > 5, "different seeds gave the same values"
