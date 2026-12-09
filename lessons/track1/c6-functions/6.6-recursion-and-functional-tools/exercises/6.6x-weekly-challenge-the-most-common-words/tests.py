"""Hidden tests for exercise 6.6x, "Weekly challenge: The most common words".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Default n')
def test_default_n():
    assert top_words('the cat and the hat. The end!') == [('the', 3), ('and', 1), ('cat', 1)], top_words('the cat and the hat. The end!')


@case('Ties are alphabetical')
def test_ties_are_alphabetical():
    assert top_words('b a b a c', 2) == [('a', 2), ('b', 2)]


@case('Empty text')
def test_empty_text():
    assert top_words('') == [] and top_words('?! ...') == []


@case('n larger than the words')
def test_n_larger_than_the_words():
    assert top_words('one two', 10) == [('one', 1), ('two', 1)]
