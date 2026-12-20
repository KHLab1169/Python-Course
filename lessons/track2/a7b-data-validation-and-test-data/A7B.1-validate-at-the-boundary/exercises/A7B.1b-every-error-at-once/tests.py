"""Hidden tests for exercise A7B.1b, "Every error at once".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A valid form has no errors')
def test_a_valid_form_has_no_errors():
    got = signup_errors({"email": "sam@example.com", "age": 30, "password": "correct horse battery"})
    assert got == [], f"a valid form should give [], but signup_errors gave {got}"


@case('Every problem is reported together')
def test_every_problem_is_reported_together():
    got = signup_errors({"email": "sam.example.com", "age": 9, "password": "hunter2"})
    want = ["email: must be an address like name@example.com", "age: must be between 13 and 120", "password: must be at least 12 characters"]
    assert got == want, f"three bad fields should give all three messages in field order: {want}, but signup_errors gave {got}"


@case('Types are checked first, one message per field')
def test_types_are_checked_first__one_message_per_field():
    got = signup_errors({"email": None, "age": True, "password": 123456789012})
    want = ["email: must be an address like name@example.com", "age: must be a whole number", "password: must be at least 12 characters"]
    assert got == want, f"wrong types should give one message per field: {want}, but signup_errors gave {got}"
    got = signup_errors({})
    assert len(got) == 3, f"an empty form should give one message for each of the three fields, but gave {got}"


@case('Password equal to the email, and unknown fields')
def test_password_equal_to_the_email__and_unknown_fields():
    got = signup_errors({"email": "Sam@Example.com", "age": 40, "password": "sam@example.com", "zip": "1", "admin": True})
    want = ["password: must not be the same as the email", "admin: unknown field", "zip: unknown field"]
    assert got == want, f"expected {want}, but signup_errors gave {got}"


@case('Email edge cases')
def test_email_edge_cases():
    ok = {"age": 30, "password": "correct horse battery"}
    for bad in ["@example.com", "sam@", "sam@example", "sam smith@example.com", "sam@@example.com"]:
        got = signup_errors({**ok, "email": bad})
        assert got == ["email: must be an address like name@example.com"], f"{bad!r} should be refused as an email, but signup_errors gave {got}"
    assert signup_errors({**ok, "email": "a.b@c.co.uk"}) == [], "'a.b@c.co.uk' is a valid email"
