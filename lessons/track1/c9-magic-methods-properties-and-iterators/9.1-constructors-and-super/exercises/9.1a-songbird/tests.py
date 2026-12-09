"""Hidden tests for exercise 9.1a, "Songbird".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Bird eats')
def test_bird_eats():
    b = Bird()
    assert b.hungry is True, 'A new Bird should be hungry'
    capture(b.eat)
    assert b.hungry is False, 'After eat() the bird should no longer be hungry'


@case('SongBird is still hungry at first')
def test_songbird_is_still_hungry_at_first():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    assert issubclass(SongBird, Bird), 'SongBird should be a subclass of Bird'
    s = make(SongBird, (), ('Tweet',))
    assert getattr(s, 'hungry', None) is True, 'SongBird should call super().__init__() so it starts hungry'
    capture(s.eat)
    assert s.hungry is False, 'SongBird should be able to eat'


@case('SongBird adds a sound')
def test_songbird_adds_a_sound():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    s = make(SongBird, (), ('Tweet',))
    extra = (set(vars(s)) - set(vars(Bird()))) | (set(vars(SongBird)) - set(vars(Bird)) - {'__init__', '__doc__', '__module__', '__qualname__', '__firstlineno__', '__static_attributes__'})
    assert extra, 'SongBird should add something of its own, such as a sound attribute or a sing method'
