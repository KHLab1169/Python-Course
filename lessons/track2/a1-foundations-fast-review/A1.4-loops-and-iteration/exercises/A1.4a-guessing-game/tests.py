"""Hidden tests for exercise A1.4a, "Guessing game".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('hint')
def test_hint():
    assert hint(10, 50) == 'Higher' and hint(90, 50) == 'Lower' and hint(50, 50) == 'Correct', 'hint should return Higher, Lower or Correct'


@case('Counts attempts')
def test_counts_attempts():
    n, p = capture(play, 50, stdin='10\n90\n50\n')
    assert n == 3, 'Guessing 10, 90, then 50 should take 3 attempts'
    assert 'higher' in p.lower() and 'lower' in p.lower(), 'Print the hint after each wrong guess'


@case('Invalid input does not cost a try')
def test_invalid_input_does_not_cost_a_try():
    n, p = capture(play, 50, stdin='abc\n50\n')
    assert n == 1, 'Typing abc should not count as a try, so 50 on the next line is attempt 1'


@case('Out of tries')
def test_out_of_tries():
    n, p = capture(play, 42, 2, stdin='1\n2\n')
    assert n is None, 'play should return None when the tries run out'
    assert '42' in p, 'Reveal the secret number when the player runs out of tries'
