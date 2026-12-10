"""Hidden tests for exercise A1.7b, "Mutable default trap".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Calls do not share a list')
def test_calls_do_not_share_a_list():
    assert add('a') == ['a'], 'add("a") should return ["a"]'
    assert add('b') == ['b'], 'A second call add("b") should return ["b"], not ["a", "b"]'


@case('Uses the list you pass')
def test_uses_the_list_you_pass():
    mine = ['x']
    assert add('y', mine) == ['x', 'y'] and mine == ['x', 'y'], 'add("y", ["x"]) should append to the given list'
