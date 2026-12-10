"""Hidden tests for exercise A4.1b, "Shared vs instance data".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('count is shared by the class')
def test_count_is_shared_by_the_class():
    start = Widget.count
    Widget('a'); Widget('b'); Widget('c')
    assert Widget.count == start + 3, 'Creating three widgets should add 3 to Widget.count'


@case('name belongs to each instance')
def test_name_belongs_to_each_instance():
    a, b = Widget('a'), Widget('b')
    assert a.name == 'a' and b.name == 'b', 'Each widget should keep its own name'
    assert 'count' not in vars(a), 'count should live on the class, not on each instance'
