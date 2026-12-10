"""Hidden tests for exercise 10.6b, "Reformat dates".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Reformats both dates')
def test_reformats_both_dates():
    assert '2026-10-31' in out and '2027-03-15' in out, 'Both dates should become year-month-day: 2026-10-31 and 2027-03-15'


@case('Keeps the rest of the text')
def test_keeps_the_rest_of_the_text():
    assert 'Halloween' in out and '31/10/2026' not in out, 'Print the whole sentence with the dates replaced'
