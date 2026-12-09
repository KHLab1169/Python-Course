"""Hidden tests for exercise 5.4c, "Practice: Leap years".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('2024', stdin='2024\n')
def test_2024():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['leap']
    clean = rerun(stdin='2024\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('2026', stdin='2026\n')
def test_2026():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['not leap']
    clean = rerun(stdin='2026\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('1900', stdin='1900\n')
def test_1900():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['not leap']
    clean = rerun(stdin='1900\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('2000', stdin='2000\n')
def test_2000():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['leap']
    clean = rerun(stdin='2000\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')
