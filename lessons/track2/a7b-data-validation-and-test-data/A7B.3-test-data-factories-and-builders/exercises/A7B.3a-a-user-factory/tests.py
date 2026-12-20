"""Hidden tests for exercise A7B.3a, "A user factory".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Defaults give a valid user')
def test_defaults_give_a_valid_user():
    user = make_user()
    assert isinstance(user, User), f"make_user() should return a User, got {user!r}"
    assert (user.age, user.role) == (30, "member"), f"defaults should be age 30 and role 'member', got {user}"
    assert user.name == f"user{user.id}" and user.email == f"user{user.id}.{user.id}@example.com", f"for id {user.id} the name should be 'user{user.id}' and the email 'user{user.id}.{user.id}@example.com', got {user}"


@case('Every user is unique, even with the same name')
def test_every_user_is_unique__even_with_the_same_name():
    users = [make_user(name="Ana Lima") for _ in range(3)] + make_users(3)
    assert len({u.id for u in users}) == 6, f"every user should get a new id, got {[u.id for u in users]}"
    assert len({u.email for u in users}) == 6, f"every user should get a new email, got {[u.email for u in users]}"
    first = users[0]
    assert first.email == f"ana.lima.{first.id}@example.com", f"make_user(name='Ana Lima') should get the email 'ana.lima.{first.id}@example.com', got {first.email!r}"


@case('Overrides apply, and are still validated')
def test_overrides_apply__and_are_still_validated():
    admin = make_user(role="admin", age=65, email="boss@example.com")
    assert (admin.role, admin.age, admin.email) == ("admin", 65, "boss@example.com"), f"overrides should be used as given, got {admin}"
    try:
        make_user(age=5)
    except ValueError:
        pass
    else:
        raise AssertionError("make_user(age=5) should raise ValueError from User's validation")
    group = make_users(2, role="admin")
    assert len(group) == 2 and all(u.role == "admin" for u in group), f"make_users(2, role='admin') should give two admins, got {group}"


@case('Unknown overrides are refused')
def test_unknown_overrides_are_refused():
    for bad in [{"rol": "admin"}, {"role": "admin", "emial": "x@y.z"}]:
        try:
            make_user(**bad)
        except TypeError as error:
            name = [k for k in bad if k not in ("role",)][0]
            assert name in str(error), f"the TypeError should name {name!r}, but said {str(error)!r}"
        else:
            raise AssertionError(f"make_user(**{bad}) should raise TypeError for the unknown field")
