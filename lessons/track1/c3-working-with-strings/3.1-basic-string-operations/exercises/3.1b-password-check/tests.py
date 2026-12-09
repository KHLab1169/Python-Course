"""Hidden tests for exercise 3.1b, "Password check".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('sunny7day passes both', stdin='sunny7day\n')
def test_sunny7day_passes_both():
    assert out.count('True') == 2, 'sunny7day contains a 7 and has 9 characters: both should be True'


@case('abc fails both', stdin='abc\n')
def test_abc_fails_both():
    assert out.count('False') == 2, 'abc has no 7 and is too short: both should be False'


@case('Exactly 8 characters counts', stdin='7abcdefg\n')
def test_exactly_8_characters_counts():
    assert out.count('True') == 2, '7abcdefg has exactly 8 characters, which is enough'
