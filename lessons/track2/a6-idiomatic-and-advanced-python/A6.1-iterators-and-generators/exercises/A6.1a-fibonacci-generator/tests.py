"""Hidden tests for exercise A6.1a, "Fibonacci generator".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('first 20 values')
def test_first_20_values():
    from itertools import islice
    first = list(islice(fibonacci(), 20))
    assert first[:6] == [0, 1, 1, 2, 3, 5], f'Should start 0, 1, 1, 2, 3, 5, got {first[:6]}'
    assert first[-1] == 4181, 'The 20th value should be 4181'


@case('it is a generator')
def test_it_is_a_generator():
    import types
    assert isinstance(fibonacci(), types.GeneratorType), 'fibonacci() should be a generator function (use yield)'
