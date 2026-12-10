"""Hidden tests for exercise A4.5a, "Dataclass conversion".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Contact tags are not shared')
def test_contact_tags_are_not_shared():
    a = Contact('Ana', '514-555-0199')
    b = Contact('Ben', '438-555-0123')
    a.tags.append('work')
    assert b.tags == [], 'Each Contact needs its own tags list (use field(default_factory=list))'


@case('Vector2D is frozen and hashable')
def test_vector2d_is_frozen_and_hashable():
    import dataclasses
    v = Vector2D(3, 4)
    try:
        v.x = 10
    except dataclasses.FrozenInstanceError:
        pass
    else:
        raise AssertionError('Vector2D should be frozen')
    assert hash(Vector2D(3, 4)) == hash(v) and Vector2D(3, 4) == v, 'Equal frozen vectors should be equal and hash the same'
