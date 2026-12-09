"""Hidden tests for exercise 3.2b, "Mad lib".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Uses all three words', stdin='penguin\ndance\nsleepy\n')
def test_uses_all_three_words():
    assert all(w in out for w in ['penguin', 'dance', 'sleepy']), 'The sentence should use the noun, the verb and the adjective'


@case('Works with other words', stdin='robot\nsing\nshiny\n')
def test_works_with_other_words():
    assert all(w in out for w in ['robot', 'sing', 'shiny']), 'The sentence should change with the words typed'
