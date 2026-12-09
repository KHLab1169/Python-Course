"""Hidden tests for exercise 9.1b, "Book with defaults".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Year has a default')
def test_year_has_a_default():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    b = make(Book, ('Dune', 'Frank Herbert'), ('Dune',))
    assert hasattr(b, 'year'), 'Store the year on the book (with a default value)'


@case('Readable repr')
def test_readable_repr():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    b = make(Book, ('Dune', 'Frank Herbert'), ('Dune',))
    r = repr(b)
    assert 'object at' not in r, 'Add a __repr__ so the book prints nicely'
    assert 'Dune' in r, 'The repr should include the title'


@case('Repr includes the year when given')
def test_repr_includes_the_year_when_given():
    b = None
    for args, kw in [(('Dune', 'Frank Herbert'), {'year': 1965}), (('Dune',), {'year': 1965}), (('Dune', 'Frank Herbert', 1965), {})]:
        try:
            b = Book(*args, **kw)
            break
        except TypeError:
            pass
    assert b is not None, 'Book should accept a year'
    assert '1965' in repr(b), 'When a year is given, the repr should show it'
