"""Hidden tests for exercise 2.5a, "Shopping list".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('The rest is sorted')
def test_the_rest_is_sorted():
    lists = [v for k, v in ns.items() if not k.startswith('__') and isinstance(v, list) and v and all(isinstance(x, str) for x in v)]
    assert lists, 'Keep the shopping items in a list'
    assert any(len(l) >= 2 and l == sorted(l) for l in lists), 'After sort(), the remaining list should be in alphabetical order'
    # Look for a real call, not text in a comment, and not a sorted(...) whose result is thrown away.
    import ast
    tree = ast.parse(code)
    thrown_away = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Expr)}
    sorts = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and ((isinstance(n.func, ast.Attribute) and n.func.attr == 'sort')
             or (isinstance(n.func, ast.Name) and n.func.id == 'sorted' and id(n) not in thrown_away))
    ]
    assert sorts, 'Sort the rest with .sort() (the items left may already look sorted, but the task asks you to sort them). sorted() on its own line makes a new list and throws it away'


@case('Prints the list')
def test_prints_the_list():
    assert out.count('[') >= 2, 'Print the list before and after your changes'
