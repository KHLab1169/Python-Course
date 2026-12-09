"""Hidden tests for exercise 1.6a, "Quote practice".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Exact sentence, three times')
def test_exact_sentence_three_times():
    target = 'She said "It' + "'s fine" + '"'
    assert out.count(target) >= 3, 'Print the sentence She said "It' + "'s fine" + '" exactly, three times'
