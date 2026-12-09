"""Hidden tests for exercise 15.2c, "Practice: Match a route like Flask does".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Fixed routes')
def test_fixed_routes():
    assert match("/about", "/about") == {}
    assert match("/about", "/about/") == {}
    assert match("/", "/") == {}
    assert match("/about", "/contact") is None


@case('Captures')
def test_captures():
    assert match("/users/<name>", "/users/ada") == {"name": "ada"}
    assert match("/users/<name>/posts/<slug>", "/users/bo/posts/hello-world") == {"name": "bo", "slug": "hello-world"}


@case('Whole numbers')
def test_whole_numbers():
    assert match("/posts/<int:id>", "/posts/42") == {"id": 42}
    assert match("/posts/<int:id>", "/posts/latest") is None
    assert match("/posts/<int:id>", "/posts/-1") is None


@case('Lengths must agree')
def test_lengths_must_agree():
    assert match("/users/<name>", "/users/ada/") == {"name": "ada"}
    assert match("/users/<name>", "/users") is None
    assert match("/users/<name>", "/users/ada/extra") is None
    assert match("/users/<name>", "/users//") is None, "an empty part is not captured"
