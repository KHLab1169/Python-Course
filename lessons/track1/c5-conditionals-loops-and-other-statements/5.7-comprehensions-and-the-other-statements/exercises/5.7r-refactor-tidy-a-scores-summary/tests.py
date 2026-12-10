"""Hidden tests for exercise 5.7r, "Refactor: Tidy a scores summary".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Some pass', stdin='40\n90\n55\n\n')
def test_some_pass():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['passed: [90, 55]', 'count: 2']
    clean = rerun(stdin='40\n90\n55\n\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    assert lines[-len(want):] == want, 'The last lines printed should be: ' + ' / '.join(want) + '. Yours: ' + (' / '.join(lines[-len(want):]) or '(nothing)')


@case('None pass', stdin='10\n\n')
def test_none_pass():
    WRAP = 'import builtins as _bi\n_real_input = _bi.input\ndef input(prompt=\'\'):\n    return _real_input(str(prompt) + \'\\n\' if prompt else \'\')\n'
    want = ['none passed']
    clean = rerun(stdin='10\n\n', source=WRAP + code)
    lines = [l.rstrip() for l in clean.rstrip().split('\n')] if clean.strip() else []
    assert lines[-len(want):] == want, 'The last lines printed should be: ' + ' / '.join(want) + '. Yours: ' + (' / '.join(lines[-len(want):]) or '(nothing)')


@case('Cleaned up', static=True)
def test_cleaned_up():
    from pro_notes import pro_notes
    _left = [n for n in pro_notes(code) if n['rule'] in ['comp', 'aug', 'truthy']]
    assert not _left, 'Still to clean up: ' + '; '.join('line %d: %s' % (n['line'], n['title']) for n in _left)
