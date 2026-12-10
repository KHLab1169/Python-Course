"""Hidden tests for exercise 6.2a, "Does it change?".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case("A function changes the caller's list")
def test_a_function_changes_the_caller_s_list():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    found = False
    for f in funcs:
        lst = ['a']
        try:
            capture(f, lst)
        except Exception:
            continue
        if len(lst) > 1:
            found = True
    assert found, 'One function should append to the list it is given, so the change shows outside'


@case('A function takes a number')
def test_a_function_takes_a_number():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    ok = False
    for f in funcs:
        try:
            capture(f, 10)
            ok = True
        except Exception:
            pass
    assert ok, 'Write a function that takes a number and adds 1 to it'
    assert out.strip(), 'Print the values outside the functions to show which one changed'
