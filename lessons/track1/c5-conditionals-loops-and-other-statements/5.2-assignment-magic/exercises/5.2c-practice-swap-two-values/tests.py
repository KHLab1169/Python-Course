"""Hidden tests for exercise 5.2c, "Practice: Swap two values".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Words', stdin='left\nright\n')
def test_words():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['right left']
    clean = rerun(stdin='left\nright\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('Numbers', stdin='1\n2\n')
def test_numbers():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['2 1']
    clean = rerun(stdin='1\n2\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('Equal', stdin='x\nx\n')
def test_equal():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['x x']
    clean = rerun(stdin='x\nx\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')
