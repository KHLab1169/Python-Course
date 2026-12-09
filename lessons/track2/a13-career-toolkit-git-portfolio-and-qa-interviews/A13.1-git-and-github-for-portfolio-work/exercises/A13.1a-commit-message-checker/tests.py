"""Hidden tests for exercise A13.1a, "Commit message checker".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A good header has no problems')
def test_a_good_header_has_no_problems():
    assert check_commit('feat(api): add shift endpoint') == [], 'feat(api): add shift endpoint follows every rule'
    assert check_commit('fix: handle empty input') == [], 'The scope is optional: fix: handle empty input is fine'
    assert check_commit('feat!: drop Python 3.9 support') == [], 'A ! before the colon marks a breaking change and is allowed'


@case('Empty and malformed messages')
def test_empty_and_malformed_messages():
    assert check_commit('') == ['empty'], 'An empty message gives ["empty"]'
    assert check_commit('   \n') == ['empty'], 'A message of only whitespace counts as empty'
    assert check_commit('wip') == ['format'], 'A header without type: summary gives ["format"]'
    assert check_commit('fix:no space') == ['format'], 'There must be exactly one space after the colon'
    assert check_commit('Fix: something') == ['format'], 'Types are lower case, so Fix: is a format problem'


@case('Unknown type')
def test_unknown_type():
    assert check_commit('feature: add login') == ['type'], 'feature is not one of the allowed types (feat is)'


@case('Summary rules: period and capital letter')
def test_summary_rules_period_and_capital_letter():
    assert check_commit('fix: correct rounding.') == ['period'], 'The summary must not end with a period'
    assert check_commit('fix: Correct rounding') == ['case'], 'The summary starts with a lower-case letter'
    assert check_commit('fix: Correct rounding.') == ['period', 'case'], 'Report period before case'


@case('Header longer than 72 characters')
def test_header_longer_than_72_characters():
    h = 'docs: ' + 'x' * 67
    assert len(h) == 73
    assert check_commit(h) == ['length'], 'A 73-character header is too long'
    assert check_commit(h[:-1]) == [], 'Exactly 72 characters is still fine'


@case('Blank line before the body')
def test_blank_line_before_the_body():
    assert check_commit('fix: handle empty input\n\nThe parser crashed on an empty file.') == [], 'Header, blank line, body is the right shape'
    assert check_commit('fix: handle empty input\nThe parser crashed.') == ['blank-line'], 'The second line must be blank when there is a body'


@case('Several problems in the documented order')
def test_several_problems_in_the_documented_order():
    assert check_commit('feature: Add logins everywhere so that every user of the system can sign in.\nbody') == ['type', 'length', 'period', 'case', 'blank-line'], 'Order: type, length, period, case, blank-line'
