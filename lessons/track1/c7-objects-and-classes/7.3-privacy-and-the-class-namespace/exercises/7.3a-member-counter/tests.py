"""Hidden tests for exercise 7.3a, "Member counter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Counts members on the class')
def test_counts_members_on_the_class():
    def make(cls, *options):
        for args in options:
            try:
                return cls(*args)
            except TypeError:
                pass
        raise AssertionError('Could not create a ' + cls.__name__ + ' with any of these arguments: ' + ', '.join(map(repr, options)))
    before = {k: v for k, v in vars(Member).items() if isinstance(v, int) and not isinstance(v, bool)}
    assert before, 'Give Member a class attribute (an int) that holds the count'
    for _ in range(3):
        make(Member, ('x',), ())
    after = {k: v for k, v in vars(Member).items() if k in before}
    assert any(after[k] - before[k] == 3 for k in before), 'Creating 3 members should add 3 to the class attribute (use Member.count += 1, not self.count)'
