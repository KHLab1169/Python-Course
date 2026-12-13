"""Hidden tests for exercise A4.Pa, "Model".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('checkout and return')
def test_checkout_and_return():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'Dune', 'Herbert'))
    lib.add_member(Member('m1', 'Noor'))
    lib.checkout('b1', 'm1', date(2026, 10, 1))
    assert not lib.is_available('b1'), 'A checked-out book should not be available'
    lib.return_book('b1', date(2026, 10, 5))
    assert lib.is_available('b1'), 'A returned book should be available again'


@case("a book on loan can't be lent twice")
def test_a_book_on_loan_can_t_be_lent_twice():
    from datetime import date, timedelta
    lib = Library()
    lib.add_book(Book('b1', 'Dune', 'Herbert'))
    lib.add_member(Member('m1', 'Noor'))
    lib.add_member(Member('m2', 'Ana'))
    lib.checkout('b1', 'm1', date(2026, 10, 1))
    try:
        lib.checkout('b1', 'm2', date(2026, 10, 2))
    except LibraryError:
        pass
    else:
        raise AssertionError('Checking out a book already on loan should raise LibraryError')


@case('unknown book or member is refused')
def test_unknown_book_or_member_is_refused():
    from datetime import date, timedelta
    lib = Library()
    lib.add_member(Member('m1', 'Noor'))
    try:
        lib.checkout('nope', 'm1', date(2026, 10, 1))
    except LibraryError:
        pass
    else:
        raise AssertionError('Checking out an unknown book should raise LibraryError')
