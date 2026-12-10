"""Hidden tests for exercise A1.Pa, "Menu loop".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Add and search ignoring case')
def test_add_and_search_ignoring_case():
    b = {}
    add_contact(b, 'Ada Lovelace', '555-0100', 'ada@example.com')
    assert search(b, 'LOVE') == ['Ada Lovelace'], 'search(book, "LOVE") should find Ada Lovelace'


@case('Delete reports success')
def test_delete_reports_success():
    b = {}
    add_contact(b, 'Bo', '1', 'b@x.io')
    assert delete_contact(b, 'Bo') is True and 'Bo' not in b, 'Deleting an existing contact should return True'
    assert delete_contact(b, 'Nobody') is False, 'Deleting a missing contact should return False'


@case('Menu adds and lists')
def test_menu_adds_and_lists():
    b = {}
    _, p = capture(menu, b, stdin='a\nGrace Hopper\n555-0199\ngrace@example.com\nl\nq\n')
    assert 'Grace Hopper' in b, 'Choosing a and typing the fields should add the contact'
    assert p.count('Grace Hopper') >= 1, 'Choosing l should list the contacts'
