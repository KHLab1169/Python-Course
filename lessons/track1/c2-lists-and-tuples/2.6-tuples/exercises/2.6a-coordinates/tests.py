"""Hidden tests for exercise 2.6a, "Coordinates".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A list of three tuples')
def test_a_list_of_three_tuples():
    pts = [v for v in ns.values() if isinstance(v, list) and len(v) == 3 and all(isinstance(p, tuple) and len(p) == 2 for p in v)]
    assert pts, 'Keep three (x, y) tuples in one list'


@case('Each point is printed')
def test_each_point_is_printed():
    pts = [v for v in ns.values() if isinstance(v, list) and len(v) == 3 and all(isinstance(p, tuple) for p in v)]
    missing = [p for p in pts[0] if str(p) not in out] if pts else []
    assert pts and not missing, 'Print each point as a tuple, for example print(points[0]) shows (1, 2). Not found in your output: ' + ', '.join(map(str, missing)) + '. The test reads your list as it is when the program ends.'
