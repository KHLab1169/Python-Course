"""Hidden tests for exercise 9.6b, "All solutions".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Four queens')
def test_four_queens():
    import inspect
    gens = [v for k, v in ns.items() if inspect.isgeneratorfunction(v) and v.__code__.co_filename == 'solution.py']
    f = ns.get('queens') or gens[0]
    sols = sorted(tuple(s) for s in f(4))
    assert sols == [(1, 3, 0, 2), (2, 0, 3, 1)], 'queens(4) should give exactly two solutions: (1, 3, 0, 2) and (2, 0, 3, 1)'


@case('92 solutions for 8 queens')
def test_92_solutions_for_8_queens():
    import inspect
    gens = [v for k, v in ns.items() if inspect.isgeneratorfunction(v) and v.__code__.co_filename == 'solution.py']
    f = ns.get('queens') or gens[0]
    assert sum(1 for _ in f(8)) == 92, 'There should be 92 solutions for 8 queens'


@case('Prints a board')
def test_prints_a_board():
    assert 'Q' in out and '92' in out, 'Print the number of solutions (92) and draw one board using Q for queens'
