"""Hidden tests for exercise 7.2a, "Dog class".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Stores the name')
def test_stores_the_name():
    d = Dog('Rex')
    assert getattr(d, 'name', None) == 'Rex', "Dog('Rex').name should be 'Rex'"


@case("speak uses the dog's name")
def test_speak_uses_the_dog_s_name():
    def text_of(f, *a, **k):
        r, p = capture(f, *a, **k)
        return r if isinstance(r, str) else p
    t = text_of(Dog('Fido').speak)
    assert 'Fido' in t, 'speak() should include the dog\'s own name, using self.name'


@case('Two dogs speak')
def test_two_dogs_speak():
    assert len([l for l in out.splitlines() if l.strip()]) >= 2, 'Create two dogs and print what each one says'
