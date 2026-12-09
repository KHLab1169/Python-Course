"""Hidden tests for exercise 9.3c, "Practice: A temperature with properties".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Computed fahrenheit')
def test_computed_fahrenheit():
    assert Temperature(100).fahrenheit == 212.0 and Temperature(0).fahrenheit == 32.0


@case('Setting fahrenheit')
def test_setting_fahrenheit():
    t = Temperature(0)
    t.fahrenheit = 212
    assert t.celsius == 100.0


@case('Class method')
def test_class_method():
    t = Temperature.from_fahrenheit(32)
    assert isinstance(t, Temperature) and t.celsius == 0.0


@case('Absolute zero')
def test_absolute_zero():
    assert Temperature(-273.15).celsius == -273.15
    for make in (lambda: Temperature(-300), lambda: setattr(Temperature(0), 'celsius', -274)):
        try:
            make()
        except ValueError:
            continue
        raise AssertionError('Temperatures below -273.15 must raise ValueError, in __init__ and when setting celsius')
