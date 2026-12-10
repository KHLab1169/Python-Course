"""Hidden tests for exercise 10.6c, "Practice: Find the email addresses".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Two addresses')
def test_two_addresses():
    assert find_emails('Write to ada@example.com or ben.ng@mail.example.org.') == ['ada@example.com', 'ben.ng@mail.example.org'], 'The final full stop is not part of the address'


@case('Plus and hyphen')
def test_plus_and_hyphen():
    assert find_emails('cy+news@my-site.co.uk, done') == ['cy+news@my-site.co.uk']


@case('None found')
def test_none_found():
    assert find_emails('no addresses here') == [] and find_emails('name@localhost') == []
