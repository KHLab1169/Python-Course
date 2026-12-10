"""Hidden tests for exercise 10.2c, "Practice: The public names of a module".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Without __all__')
def test_without_all():
    import types
    m = types.ModuleType('demo')
    m.helper = 1; m._secret = 2; m.greet = 3
    assert public_names(m) == ['greet', 'helper']


@case('With __all__')
def test_with_all():
    import types
    m = types.ModuleType('demo')
    m.helper = 1; m.greet = 3; m.__all__ = ['greet']
    assert public_names(m) == ['greet'], 'When __all__ exists, return exactly its names, sorted'


@case('A real module')
def test_a_real_module():
    import math
    names = public_names(math)
    assert 'sqrt' in names and not any(n.startswith('_') for n in names) and names == sorted(names)
