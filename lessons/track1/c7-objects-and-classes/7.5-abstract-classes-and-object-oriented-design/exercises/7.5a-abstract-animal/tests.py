"""Hidden tests for exercise 7.5a, "Abstract animal".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Animal cannot be created')
def test_animal_cannot_be_created():
    import inspect
    assert inspect.isabstract(Animal), 'Animal should be abstract: inherit from ABC and mark sound with @abstractmethod'
    for args in [('x',), ()]:
        try:
            Animal(*args)
            raise AssertionError('Creating an Animal directly should fail with a TypeError')
        except TypeError:
            pass


@case('Cat works')
def test_cat_works():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    def text_of(f, *a, **k):
        r, p = capture(f, *a, **k)
        return r if isinstance(r, str) else p
    cat = make(Cat, ('Tom',), ())
    assert isinstance(cat, Animal), 'Cat should be a subclass of Animal'
    assert text_of(cat.sound).strip(), 'cat.sound() should return or print a sound'
