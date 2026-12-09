"""Hidden tests for exercise 5.2a, "Swap".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Values are swapped')
def test_values_are_swapped():
    assert a == 'right' and b == 'left', 'After the swap, a should be right and b should be left'


@case('No temporary variable')
def test_no_temporary_variable():
    extra = [k for k, v in ns.items() if v == 'left' and k not in ('b',) and not k.startswith('__')]
    assert not extra, 'Swap with a, b = b, a instead of a temporary variable'
