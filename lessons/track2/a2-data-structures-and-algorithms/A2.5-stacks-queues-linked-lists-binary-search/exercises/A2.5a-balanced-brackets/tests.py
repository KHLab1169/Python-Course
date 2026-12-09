"""Hidden tests for exercise A2.5a, "Balanced brackets".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Balanced strings')
def test_balanced_strings():
    for t in ['', '()', '()[]{}', '{[()]}', 'f(a[0], {b: c})']:
        assert is_balanced(t) is True, f'{t!r} is balanced'


@case('Unbalanced strings')
def test_unbalanced_strings():
    for t in ['(', ')', '(]', '{{[]}']:
        assert is_balanced(t) is False, f'{t!r} is not balanced'


@case('Wrong order')
def test_wrong_order():
    assert is_balanced('([)]') is False, '([)] has the right counts but closes in the wrong order'
