"""Hidden tests for exercise A4.Pb, "Rules".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('loan limit of 3')
def test_loan_limit_of_3():
    from datetime import date, timedelta
    lib = Library()
    for i in range(4):
        lib.add_book(Book(f'b{i}', f'T{i}', 'A'))
    lib.add_member(Member('m1', 'Noor'))
    d = date(2026, 10, 1)
    for i in range(3):
        lib.checkout(f'b{i}', 'm1', d)
    try:
        lib.checkout('b3', 'm1', d)
    except LibraryError:
        pass
    else:
        raise AssertionError('A fourth active loan should raise LibraryError')


@case('fine of 25 cents per late day')
def test_fine_of_25_cents_per_late_day():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'T', 'A'))
    lib.add_member(Member('m1', 'Noor'))
    d = date(2026, 10, 1)
    lib.checkout('b1', 'm1', d)
    fine = lib.return_book('b1', d + timedelta(days=18))
    assert fine == 100, f'Returned 4 days late should cost 100 cents, got {fine}'


@case('returning on time costs nothing')
def test_returning_on_time_costs_nothing():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'T', 'A'))
    lib.add_member(Member('m1', 'Noor'))
    d = date(2026, 10, 1)
    lib.checkout('b1', 'm1', d)
    assert lib.return_book('b1', d + timedelta(days=3)) == 0, 'An early return should have no fine'


@case('overdue books block new loans')
def test_overdue_books_block_new_loans():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'T', 'A')); lib.add_book(Book('b2', 'U', 'A'))
    lib.add_member(Member('m1', 'Noor'))
    d = date(2026, 10, 1)
    lib.checkout('b1', 'm1', d)
    try:
        lib.checkout('b2', 'm1', d + timedelta(days=20))
    except LibraryError:
        pass
    else:
        raise AssertionError('A member with an overdue book should not get a new loan')
