"""Hidden tests for exercise 3.1a, "Initials".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('ada lovelace gives A.L.', stdin='ada\nlovelace\n')
def test_ada_lovelace_gives_a_l():
    assert 'A.L.' in out, 'For ada lovelace, print A.L.'


@case('Grace Hopper gives G.H.', stdin='Grace\nHopper\n')
def test_grace_hopper_gives_g_h():
    assert 'G.H.' in out, 'For Grace Hopper, print G.H.'
