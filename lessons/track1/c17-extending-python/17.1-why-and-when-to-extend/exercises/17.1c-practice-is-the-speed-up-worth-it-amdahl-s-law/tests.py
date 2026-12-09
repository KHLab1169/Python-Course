"""Hidden tests for exercise 17.1c, "Practice: Is the speed-up worth it? Amdahl's law".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Speed-ups')
def test_speed_ups():
    assert abs(speedup(0.5, 2) - 4 / 3) < 1e-9
    assert abs(speedup(0.9, 10) - 1 / 0.19) < 1e-9
    assert speedup(0, 100) == 1, 'speeding up nothing changes nothing'
    assert speedup(1, 8) == 8, 'speeding up everything gives the full factor'


@case('Worth it?')
def test_worth_it():
    assert worth_it(0.9, 10, 5) is True
    assert worth_it(0.2, 1000, 1.5) is False, 'only 20% of the time: at best 1.25x'
    assert worth_it(0.5, 2, 4 / 3) is True, 'exactly the goal counts'


@case('The ceiling')
def test_the_ceiling():
    assert abs(best_possible(0.9) - 10) < 1e-9
    assert abs(best_possible(0.75) - 4) < 1e-9
    assert best_possible(1) == float('inf')
    assert best_possible(0) == 1


@case('Bad inputs')
def test_bad_inputs():
    try:
        speedup(1.5, 2)
    except ValueError:
        pass
    else:
        raise AssertionError('speedup(1.5, 2) should raise ValueError')
    try:
        speedup(-0.1, 2)
    except ValueError:
        pass
    else:
        raise AssertionError('speedup(-0.1, 2) should raise ValueError')
    try:
        speedup(0.5, 0)
    except ValueError:
        pass
    else:
        raise AssertionError('speedup(0.5, 0) should raise ValueError')
    try:
        speedup(0.5, -3)
    except ValueError:
        pass
    else:
        raise AssertionError('speedup(0.5, -3) should raise ValueError')
