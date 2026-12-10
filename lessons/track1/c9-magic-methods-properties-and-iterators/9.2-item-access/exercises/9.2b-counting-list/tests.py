"""Hidden tests for exercise 9.2b, "Counting list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Still works like a list')
def test_still_works_like_a_list():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    cls = next(c for c in classes if issubclass(c, list))
    cl = cls(range(10))
    assert cl[2] + cl[4] == 6, 'Reading items should still work: cl[2] + cl[4] is 6'
    cl.append(10)
    assert len(cl) == 11, 'List methods like append should still work'


@case('Counts reads')
def test_counts_reads():
    classes = [v for k, v in ns.items() if isinstance(v, type) and getattr(v, '__module__', '') in ('solution', '__main__')]
    cls = next(c for c in classes if issubclass(c, list))
    cl = cls(range(10))
    start = {k: v for k, v in vars(cl).items() if isinstance(v, int)}
    assert start, 'Keep the count in an attribute, such as self.reads = 0'
    cl[2]
    cl[4]
    now = vars(cl)
    assert any(now[k] - start[k] == 2 for k in start), 'Reading two items by index should add 2 to the count'
