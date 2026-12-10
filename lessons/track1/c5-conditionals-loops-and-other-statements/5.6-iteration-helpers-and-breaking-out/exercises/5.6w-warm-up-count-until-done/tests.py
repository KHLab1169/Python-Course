"""Hidden tests for exercise 5.6w, "Warm-up: Count until done".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Two lines', stdin='apple\npear\ndone\n')
def test_two_lines():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['2']
    clean = rerun(stdin='apple\npear\ndone\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('Nothing before done', stdin='done\n')
def test_nothing_before_done():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['0']
    clean = rerun(stdin='done\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')


@case('Numbers count too', stdin='1\n2\n3\n4\ndone\n')
def test_numbers_count_too():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['4']
    clean = rerun(stdin='1\n2\n3\n4\ndone\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    last_lines = lines[-len(want):]
    assert last_lines == want, 'The last line' + ('s' if len(want) > 1 else '') + ' printed should be: ' + ' / '.join(want) + '. Your last line' + ('s' if len(want) > 1 else '') + ' printed: ' + (' / '.join(last_lines) or '(nothing)')
