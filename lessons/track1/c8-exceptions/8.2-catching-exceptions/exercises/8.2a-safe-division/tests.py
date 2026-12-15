"""Hidden tests for exercise 8.2a, "Safe division".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Divides 10 by 4', stdin='10\n4\n')
def test_divides_10_by_4():
    assert '2.5' in out, '10 divided by 4 should print 2.5'


@case('Dividing by zero', stdin='10\n0\n')
def test_dividing_by_zero():
    assert 'zero' in out.lower(), 'Dividing by 0 should print a message about zero instead of crashing'


@case('Text that is not a number', stdin='ten\n4\n')
def test_text_that_is_not_a_number():
    # WRAP ends each input() prompt with a line break, so the last line is the message itself,
    # not "Second number: <message>": otherwise the two prompts alone would make the lines differ.
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    # from __future__ imports must stay at the very top, so they go before WRAP.
    future = ''.join(l for l in code.splitlines(True) if l.startswith('from __future__'))
    src = future + WRAP + ''.join(l for l in code.splitlines(True) if not l.startswith('from __future__'))
    z = rerun('10\n0\n', source=src)
    t = rerun('ten\n4\n', source=src)
    mine = [l for l in t.splitlines() if l.strip()][-1:]
    zero = [l for l in z.splitlines() if l.strip()][-1:]
    assert mine and mine != zero, 'Typing text should show a different message from dividing by zero'
