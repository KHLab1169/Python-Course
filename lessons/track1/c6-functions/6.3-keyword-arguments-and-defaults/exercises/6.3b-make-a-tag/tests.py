"""Hidden tests for exercise 6.3b, "Make a tag".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Default paragraph tag')
def test_default_paragraph_tag():
    assert tag('Hello') == '<p>Hello</p>', "tag('Hello') should return '<p>Hello</p>'"


@case('Other tag names')
def test_other_tag_names():
    assert tag('Big', 'h1') == '<h1>Big</h1>', "tag('Big', 'h1') should return '<h1>Big</h1>'"
    assert tag('x', name='strong') == '<strong>x</strong>', "tag('x', name='strong') should return '<strong>x</strong>'"
