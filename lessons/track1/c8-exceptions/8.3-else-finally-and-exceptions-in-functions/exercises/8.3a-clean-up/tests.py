"""Hidden tests for exercise 8.3a, "Clean up".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Prints the result and done', stdin=None)
def test_prints_the_result_and_done():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    outs = []
    for f in funcs:
        try:
            outs.append(capture(f, 6, 3)[1])
        except Exception:
            pass
    assert any('2.0' in o and 'done' in o for o in outs), 'show_ratio(6, 3) should print 2.0 and then done'


@case('Prints done after division by zero', stdin=None)
def test_prints_done_after_division_by_zero():
    import types
    funcs = [v for k, v in ns.items() if isinstance(v, types.FunctionType) and v.__code__.co_filename == 'solution.py']
    outs = []
    for f in funcs:
        try:
            outs.append(capture(f, 1, 0)[1])
        except Exception:
            pass
    assert any('done' in o for o in outs), 'show_ratio(1, 0) should still print done'
