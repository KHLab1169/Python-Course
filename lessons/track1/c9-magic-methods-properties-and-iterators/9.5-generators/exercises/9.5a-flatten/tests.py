"""Hidden tests for exercise 9.5a, "Flatten".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Flattens the example')
def test_flattens_the_example():
    assert list(flatten([1, [2, [3, 4]], 5])) == [1, 2, 3, 4, 5], 'flatten([1, [2, [3, 4]], 5]) should give 1, 2, 3, 4, 5'


@case('Handles deep and empty lists')
def test_handles_deep_and_empty_lists():
    assert list(flatten([[['deep']], [], 'text'])) == ['deep', 'text'], "flatten([[['deep']], [], 'text']) should give 'deep', 'text'"


@case('Is a generator')
def test_is_a_generator():
    import inspect
    assert inspect.isgeneratorfunction(flatten), 'flatten should be a generator: use yield instead of building a list'
