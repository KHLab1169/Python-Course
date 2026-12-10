"""Hidden tests for exercise A1.Pb, "Validation".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Valid contact is added')
def test_valid_contact_is_added():
    b = {}
    assert add_contact(b, 'Ada Lovelace', '(514) 555-0100', 'ada@example.com') is None, 'A valid contact should return None'
    assert len(b) == 1, 'The contact should be stored'


@case('Rejects duplicates in any case')
def test_rejects_duplicates_in_any_case():
    b = {}
    add_contact(b, 'Ada Lovelace', '5145550100', '')
    err = add_contact(b, 'ada lovelace', '5145550100', '')
    assert isinstance(err, str) and err, 'A duplicate name (different case) should return an error message'
    assert len(b) == 1, 'The duplicate should not be stored'


@case('Rejects a bad phone and a bad email')
def test_rejects_a_bad_phone_and_a_bad_email():
    b = {}
    assert add_contact(b, 'Bob', 'call me', '') is not None, 'A phone with letters should be rejected'
    assert add_contact(b, 'Cy', '5145550100', 'not-an-email') is not None, 'An email without @ should be rejected'
    assert b == {}, 'Rejected contacts should not be stored'


@case('Menu survives bad input and end of input')
def test_menu_survives_bad_input_and_end_of_input():
    b = {}
    _, p = capture(menu, b, stdin='zzz\na\nBob\nabc\n\n')
    assert b == {}, 'A bad phone typed in the menu should not add the contact'
