"""Hidden tests for exercise A2.2b, "Top-k".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Three longest words')
def test_three_longest_words():
    r = longest_heap('a bb cccc ddd eeeee ff')
    assert list(r) == ['eeeee', 'cccc', 'ddd'], 'Expected ["eeeee", "cccc", "ddd"], longest first'


@case('Punctuation is not part of a word')
def test_punctuation_is_not_part_of_a_word():
    r = longest_heap('Hi there, world. How wonderful!', 1)
    assert list(r) == ['wonderful'], 'Strip punctuation: the longest word is wonderful'


@case('Both versions agree')
def test_both_versions_agree():
    t = 'Although practicality beats purity. Errors should never pass silently.'
    assert list(longest_sorted(t)) == list(longest_heap(t)), 'longest_sorted and longest_heap should return the same words'
