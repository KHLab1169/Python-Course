"""Hidden tests for exercise 2.3a, "Banner".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Box around Python', stdin='Python\n')
def test_box_around_python():
    import re
    word = 'Python'
    runs = [len(r) for r in re.findall(r'\*{3,}', out)]
    assert word in out, 'The word should appear inside the box'
    assert len([r for r in runs if r >= len(word) + 2]) >= 2, 'The top and bottom borders should be at least as wide as the word plus its edges'


@case('Box grows for Programming', stdin='Programming\n')
def test_box_grows_for_programming():
    import re
    word = 'Programming'
    runs = [len(r) for r in re.findall(r'\*{3,}', out)]
    assert word in out, 'The word should appear inside the box'
    assert len([r for r in runs if r >= len(word) + 2]) >= 2, 'The top and bottom borders should be at least as wide as the word plus its edges'
