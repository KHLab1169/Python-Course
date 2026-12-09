"""Hidden tests for exercise 1.6x, "Weekly challenge: How long is the drive?".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('150 km at 60', stdin='150\n60\n')
def test_150_km_at_60():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['2 h 30 min']
    clean = rerun(stdin='150\n60\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('100 km at 100', stdin='100\n100\n')
def test_100_km_at_100():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['1 h 0 min']
    clean = rerun(stdin='100\n100\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('5 km at 60', stdin='5\n60\n')
def test_5_km_at_60():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['0 h 5 min']
    clean = rerun(stdin='5\n60\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('200 km at 90', stdin='200\n90\n')
def test_200_km_at_90():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['2 h 13 min']
    clean = rerun(stdin='200\n90\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')
