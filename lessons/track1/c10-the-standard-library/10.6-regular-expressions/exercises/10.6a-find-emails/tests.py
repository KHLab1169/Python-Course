"""Hidden tests for exercise 10.6a, "Find emails".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Finds all three addresses')
def test_finds_all_three_addresses():
    for e in ['ada@example.com', 'grace.hopper@navy.mil.us', 'linus+lists@kernel.org']:
        assert e in out, 'Missing ' + e + ': allow dots and plus signs in the name and several dots in the domain'


@case('Nothing extra')
def test_nothing_extra():
    import re
    found = set(re.findall(r'[^\s\'\",\[\]]*@[^\s\'\",\[\]]*', out))
    assert found <= {'ada@example.com', 'grace.hopper@navy.mil.us', 'linus+lists@kernel.org'}, 'Print only the email addresses, not the lone @ sign or parts of addresses'
