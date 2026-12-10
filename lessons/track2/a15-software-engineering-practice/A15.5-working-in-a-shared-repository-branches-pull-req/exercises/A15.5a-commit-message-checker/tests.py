"""Hidden tests for exercise A15.5a, "Commit message checker".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('good messages pass')
def test_good_messages_pass():
    for msg in ('fix: stop tips being split twice', 'feat(api): add shift swap endpoint\n\nStaff can now trade shifts.\nCloses #42', 'docs(read-me2): explain setup\n', 'feat!: drop Python 3.9\n\nBREAKING CHANGE: needs 3.10 or newer'):
        assert check_commit(msg) == [], f'{msg!r} follows every rule; got {check_commit(msg)!r}'


@case('the subject shape')
def test_the_subject_shape():
    want = ["subject must look like 'type(scope): summary'"]
    for msg in ('Fixed the bug', 'fix:no space', 'fix(API): caps scope', 'fix(): empty scope', 'fix: '):
        assert check_commit(msg) == want, f'{msg!r} does not match type(scope): summary; got {check_commit(msg)!r}'
    assert check_commit('update: bump deps') == ["unknown type 'update'"], 'The type must be one of TYPES'


@case('length, full stop and capital')
def test_length_full_stop_and_capital():
    long = 'fix: ' + 'x' * 70
    assert check_commit(long) == ['subject is 75 characters; keep it to 72'], 'A 75-character subject is too long; got ' + repr(check_commit(long))
    assert check_commit('fix: ' + 'x' * 67) == [], '72 characters is allowed'
    assert check_commit('fix: stop the crash.') == ['subject must not end with a full stop'], 'No full stop at the end'
    assert check_commit('fix: Stop the crash') == ['summary starts with a lower-case letter'], 'The summary starts in lower case'


@case('blank second line and breaking changes')
def test_blank_second_line_and_breaking_changes():
    assert check_commit('fix: one\nmore detail') == ['leave the second line blank'], 'The body starts on line 3'
    assert check_commit('feat(api)!: remove v1') == ["a breaking change (!) needs a 'BREAKING CHANGE: ' line in the body"], 'A ! needs a BREAKING CHANGE: line'
    assert check_commit('feat!: remove v1\n\nbreaking change: v1 is gone') == ["a breaking change (!) needs a 'BREAKING CHANGE: ' line in the body"], 'The marker is upper case and starts a line'


@case('several problems, in rule order')
def test_several_problems_in_rule_order():
    got = check_commit('Fixed the login page and the logout page and three other things on the way.\nalso tests')
    assert got == ["subject must look like 'type(scope): summary'", 'subject is 75 characters; keep it to 72', 'subject must not end with a full stop', 'leave the second line blank'], 'Report every broken rule in order; got ' + repr(got)
    got = check_commit('feature: Add it.')
    assert got == ["unknown type 'feature'", 'subject must not end with a full stop', 'summary starts with a lower-case letter'], 'got ' + repr(got)
