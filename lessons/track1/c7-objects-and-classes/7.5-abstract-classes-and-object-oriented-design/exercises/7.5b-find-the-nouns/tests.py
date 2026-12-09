"""Hidden tests for exercise 7.5b, "Find the nouns".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Classes for the nouns')
def test_classes_for_the_nouns():
    classes = [k for k, v in ns.items() if isinstance(v, type) and v.__module__ in ("__main__", "solution") and not k.startswith("_")]
    assert len(classes) >= 3, f"Turn at least three nouns into classes (found {len(classes)}: {', '.join(classes) or 'none'})"


@case('Methods for the verbs')
def test_methods_for_the_verbs():
    import inspect
    classes = [v for k, v in ns.items() if isinstance(v, type) and v.__module__ in ("__main__", "solution")]
    methods = {n for c in classes for n, f in vars(c).items() if inspect.isfunction(f) and not n.startswith("__")}
    assert len(methods) >= 2, "Turn at least two verbs into methods (other than __init__), for example borrow and return_book"


@case('The skeleton runs')
def test_the_skeleton_runs():
    assert out.strip(), "Create a few objects and call a method at the end so the program prints something"
