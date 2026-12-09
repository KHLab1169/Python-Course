"""Hidden tests for exercise A4.4a, "Temperature".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('fahrenheit is computed')
def test_fahrenheit_is_computed():
    t = Celsius(100)
    assert t.fahrenheit == 212, 'Celsius(100).fahrenheit should be 212'
    t.celsius = -40
    assert t.fahrenheit == -40, 'After setting celsius to -40, fahrenheit should be -40'


@case('below absolute zero is refused')
def test_below_absolute_zero_is_refused():
    try:
        Celsius(-300)
    except ValueError:
        pass
    else:
        raise AssertionError('Celsius(-300) should raise ValueError')
    t = Celsius(0)
    try:
        t.celsius = -500
    except ValueError:
        pass
    else:
        raise AssertionError('Setting celsius below -273.15 should raise ValueError')


@case('fahrenheit is read-only')
def test_fahrenheit_is_read_only():
    t = Celsius(10)
    try:
        t.fahrenheit = 50
    except AttributeError:
        pass
    else:
        raise AssertionError('Assigning to fahrenheit should raise AttributeError (no setter)')
