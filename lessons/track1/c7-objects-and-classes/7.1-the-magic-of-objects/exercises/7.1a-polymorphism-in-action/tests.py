"""Hidden tests for exercise 7.1a, "Polymorphism in action".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A function works on all three')
def test_a_function_works_on_all_three():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    ok = False
    for f in funcs:
        try:
            for arg in ('ab', [1, 2], (3, 4)):
                capture(f, arg)
            ok = True
        except Exception:
            pass
    assert ok, 'Write a function that works on a string, a list and a tuple, for example one that uses len() or +'


@case('Shows len and + results')
def test_shows_len_and_results():
    import re
    nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?', out.replace(',', ''))]
    assert len([l for l in out.splitlines() if l.strip()]) >= 2, 'Print the results of len() and + on the string, list and tuple'
