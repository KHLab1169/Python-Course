"""Hidden tests for exercise 3.4a, "Word count".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Five words', stdin='Python is fun to learn\n')
def test_five_words():
    import re
    assert '5' in re.findall(r'\d+', out), 'Python is fun to learn has 5 words'
    assert 'Python-is-fun-to-learn' in out, 'Join the words with hyphens'


@case('Extra spaces are ignored', stdin='  extra   spaces here \n')
def test_extra_spaces_are_ignored():
    import re
    assert '3' in re.findall(r'\d+', out), 'Extra spaces should not count as words: expected 3'
    assert 'extra-spaces-here' in out, 'Expected extra-spaces-here'
