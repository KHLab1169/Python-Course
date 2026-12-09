"""Hidden tests for exercise 8.1a, "Validate age".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Accepts a normal age')
def test_accepts_a_normal_age():
    set_age(30)


@case('Negative age raises ValueError')
def test_negative_age_raises_valueerror():
    try:
        set_age(-5)
        raise AssertionError('set_age(-5) should raise ValueError')
    except ValueError:
        pass


@case('Non-int raises TypeError')
def test_non_int_raises_typeerror():
    for bad in ['30', 3.5]:
        try:
            set_age(bad)
            raise AssertionError(f'set_age({bad!r}) should raise TypeError because it is not an int')
        except TypeError:
            pass
