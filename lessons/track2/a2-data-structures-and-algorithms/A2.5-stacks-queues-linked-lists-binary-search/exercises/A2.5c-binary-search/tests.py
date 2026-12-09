"""Hidden tests for exercise A2.5c, "Binary search".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds a value')
def test_finds_a_value():
    d = [1, 2, 2, 2, 5, 8, 8, 13]
    assert binary_search(d, 5) == 4 and binary_search(d, 7) == -1, 'binary_search should return 4 for 5 and -1 for 7'


@case('First of several duplicates')
def test_first_of_several_duplicates():
    d = [1, 2, 2, 2, 5, 8, 8, 13]
    assert first_index(d, 2) == 1 and first_index(d, 8) == 5, 'first_index should return the first position: 1 for 2, 5 for 8'


@case('Agrees with bisect')
def test_agrees_with_bisect():
    import bisect, random
    rng = random.Random(3)
    for _ in range(300):
        items = sorted(rng.randint(0, 20) for _ in range(rng.randint(0, 25)))
        t = rng.randint(-1, 21)
        i = bisect.bisect_left(items, t)
        exp = i if i < len(items) and items[i] == t else -1
        assert first_index(items, t) == exp, f'first_index({items}, {t}) should be {exp}'
        f = binary_search(items, t)
        assert (f == -1) == (exp == -1) and (f == -1 or items[f] == t), f'binary_search({items}, {t}) is wrong'
