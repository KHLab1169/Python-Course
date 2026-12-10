"""Hidden tests for exercise 6.6c, "map and filter".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Doubled numbers')
def test_doubled_numbers():
    nums = ns.get('numbers', [1, 2, 3, 4, 5])
    want = str([n * 2 for n in nums])
    assert want in out, 'Print the doubled numbers, for example ' + want
    assert out.count(want) >= 2, 'Print the doubled list twice: once with map, once with a comprehension'


@case('Long words')
def test_long_words():
    ws = ns.get('words', ['a', 'tree', 'is', 'green', 'and', 'tall'])
    want = str([w for w in ws if len(w) > 3])
    assert want in out, 'Print the words longer than 3 letters: ' + want
    assert out.count(want) >= 2, 'Print the long words twice: once with filter, once with a comprehension'
