"""Hidden tests for exercise 3.1a, "Initials".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('ada lovelace gives A.L.', stdin='ada\nlovelace\n')
def test_ada_lovelace_gives_a_l():
    assert 'A.L.' in out, 'For ada lovelace, print A.L.'


@case('Kevon Romain gives K.R.', stdin='Kevon\nRomain\n')
def test_kevon_romain_gives_k_r():
    assert 'K.R.' in out, 'For Kevon Romain, print K.R.'
