"""Hidden tests for exercise A8C.3a, "Shrink a failing list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Shrinks a sum to its minimum')
def test_shrinks_a_sum_to_its_minimum():
    def check_minimal(xs, fails):
        original = list(xs)
        got = shrink_list(list(xs), fails)
        got = list(got)
        assert fails(got), f"shrink_list returned {got}, which doesn't fail: only keep candidates that still fail"
        for i in range(len(got)):
            smaller = got[:i] + got[i + 1 :]
            assert not fails(smaller), f"shrink_list({original}) returned {got}, but removing item {i} still fails ({smaller}): keep going until no simplification fails"
        for i, x in enumerate(got):
            for step in (0, x - 1 if x > 0 else x + 1):
                if abs(step) < abs(x):
                    smaller = got[:i] + [step] + got[i + 1 :]
                    assert not fails(smaller), f"shrink_list({original}) returned {got}, but {smaller} still fails: try each number at 0 and one step closer to zero"
        return got

    got = check_minimal([5, 30, 2, 41, 7], lambda xs: sum(xs) > 50)
    assert sum(got) == 51, f"for sum(xs) > 50, a minimal failing list sums to exactly 51, but shrink_list returned {got}"


@case("Removes everything that doesn't matter")
def test_removes_everything_that_doesn_t_matter():
    def check_minimal(xs, fails):
        original = list(xs)
        got = shrink_list(list(xs), fails)
        got = list(got)
        assert fails(got), f"shrink_list returned {got}, which doesn't fail: only keep candidates that still fail"
        for i in range(len(got)):
            smaller = got[:i] + got[i + 1 :]
            assert not fails(smaller), f"shrink_list({original}) returned {got}, but removing item {i} still fails ({smaller}): keep going until no simplification fails"
        for i, x in enumerate(got):
            for step in (0, x - 1 if x > 0 else x + 1):
                if abs(step) < abs(x):
                    smaller = got[:i] + [step] + got[i + 1 :]
                    assert not fails(smaller), f"shrink_list({original}) returned {got}, but {smaller} still fails: try each number at 0 and one step closer to zero"
        return got

    got = check_minimal([4, -7, 13, 0, 9, 13, 2], lambda xs: len(xs) != len(set(xs)))
    assert len(got) == 2 and got[0] == got[1], f"for 'contains a repeat', a minimal list is two equal numbers, but shrink_list returned {got}"


@case('Moves negative numbers towards zero too')
def test_moves_negative_numbers_towards_zero_too():
    def check_minimal(xs, fails):
        original = list(xs)
        got = shrink_list(list(xs), fails)
        got = list(got)
        assert fails(got), f"shrink_list returned {got}, which doesn't fail: only keep candidates that still fail"
        for i in range(len(got)):
            smaller = got[:i] + got[i + 1 :]
            assert not fails(smaller), f"shrink_list({original}) returned {got}, but removing item {i} still fails ({smaller}): keep going until no simplification fails"
        for i, x in enumerate(got):
            for step in (0, x - 1 if x > 0 else x + 1):
                if abs(step) < abs(x):
                    smaller = got[:i] + [step] + got[i + 1 :]
                    assert not fails(smaller), f"shrink_list({original}) returned {got}, but {smaller} still fails: try each number at 0 and one step closer to zero"
        return got

    got = check_minimal([3, -40, 8], lambda xs: min(xs, default=0) < -25)
    assert got == [-26], f"for 'has a number below -25', the minimal list is [-26], but shrink_list returned {got}"


@case("Doesn't change the input, and keeps what fails")
def test_doesn_t_change_the_input__and_keeps_what_fails():
    def check_minimal(xs, fails):
        original = list(xs)
        got = shrink_list(list(xs), fails)
        got = list(got)
        assert fails(got), f"shrink_list returned {got}, which doesn't fail: only keep candidates that still fail"
        for i in range(len(got)):
            smaller = got[:i] + got[i + 1 :]
            assert not fails(smaller), f"shrink_list({original}) returned {got}, but removing item {i} still fails ({smaller}): keep going until no simplification fails"
        for i, x in enumerate(got):
            for step in (0, x - 1 if x > 0 else x + 1):
                if abs(step) < abs(x):
                    smaller = got[:i] + [step] + got[i + 1 :]
                    assert not fails(smaller), f"shrink_list({original}) returned {got}, but {smaller} still fails: try each number at 0 and one step closer to zero"
        return got

    xs = [9, 1, 9]
    copy = list(xs)
    got = check_minimal(xs, lambda ys: len(ys) >= 2 and ys[0] > ys[-1])
    assert xs == copy, f"shrink_list changed the list it was given, from {copy} to {xs}"
    assert got == [1, 0], f"for 'first item bigger than the last', the minimal list is [1, 0], but shrink_list returned {got}"
