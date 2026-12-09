"""Hidden tests for exercise 9.5b, "Even numbers".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('First ten even numbers')
def test_first_ten_even_numbers():
    import inspect
    gens = [v for k, v in ns.items() if inspect.isgeneratorfunction(v) and v.__code__.co_filename == 'solution.py']
    import itertools
    assert gens, 'Write a generator function that uses yield'
    first = list(itertools.islice(gens[0](), 10))
    assert first in ([0, 2, 4, 6, 8, 10, 12, 14, 16, 18], [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]), 'The first ten values should be 0, 2, 4, ..., 18'


@case('Goes on forever')
def test_goes_on_forever():
    import inspect
    gens = [v for k, v in ns.items() if inspect.isgeneratorfunction(v) and v.__code__.co_filename == 'solution.py']
    import itertools
    assert len(list(itertools.islice(gens[0](), 1000))) == 1000, 'The generator should never stop: use while True'


@case('Prints the first ten')
def test_prints_the_first_ten():
    assert '18' in out, 'Print the first ten even numbers'
