"""Hidden tests for exercise 2.5b, "Sort by length".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Shortest first')
def test_shortest_first():
    import ast, re
    found = []
    for m in re.findall(r'\[[^\[\]]*\]', out):
        try:
            v = ast.literal_eval(m)
        except Exception:
            continue
        if isinstance(v, list) and len(v) >= 3 and all(isinstance(x, str) for x in v):
            found.append(v)
    lens = lambda l: [len(x) for x in l]
    assert any(lens(l) == sorted(lens(l)) and len(set(lens(l))) > 1 for l in found), 'Print the words sorted from shortest to longest'


@case('Longest first')
def test_longest_first():
    import ast, re
    found = []
    for m in re.findall(r'\[[^\[\]]*\]', out):
        try:
            v = ast.literal_eval(m)
        except Exception:
            continue
        if isinstance(v, list) and len(v) >= 3 and all(isinstance(x, str) for x in v):
            found.append(v)
    lens = lambda l: [len(x) for x in l]
    assert any(lens(l) == sorted(lens(l), reverse=True) and len(set(lens(l))) > 1 for l in found), 'Print the words sorted from longest to shortest'
