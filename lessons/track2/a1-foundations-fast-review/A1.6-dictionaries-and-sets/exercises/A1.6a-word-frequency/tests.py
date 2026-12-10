"""Hidden tests for exercise A1.6a, "Word frequency".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Most common first')
def test_most_common_first():
    r = top_words('the cat and the hat and the bat')
    assert r[0] == ('the', 3) and r[1] == ('and', 2), 'Expected [("the", 3), ("and", 2), ...] for this sentence'


@case('Ignores case and punctuation')
def test_ignores_case_and_punctuation():
    r = top_words('Hello, hello! HELLO. world')
    assert r[0] == ('hello', 3), 'Hello, hello! and HELLO. should all count as hello'


@case('Respects n')
def test_respects_n():
    assert len(top_words('a b c d e f g', 3)) == 3, 'top_words(text, 3) should return 3 pairs'
