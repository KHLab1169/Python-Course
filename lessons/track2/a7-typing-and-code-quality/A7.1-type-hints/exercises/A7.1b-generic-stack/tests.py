"""Hidden tests for exercise A7.1b, "Generic stack".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('Last in, first out')
def test_last_in_first_out():
    stack = Stack()
    for item in (1, 2, 3):
        stack.push(item)
    assert stack.peek() == 3, f"After pushing 1, 2 and 3, peek() gave {stack.peek()!r}"
    assert [stack.pop(), stack.pop(), stack.pop()] == [3, 2, 1], "pop() should return 3, then 2, then 1"


@case('An empty stack')
def test_an_empty_stack():
    for name in ("pop", "peek"):
        try:
            got = getattr(Stack(), name)()
        except IndexError:
            continue
        raise AssertionError(f"{name}() on an empty Stack should raise IndexError, but it returned {got!r}")


@case('Stacks are separate')
def test_stacks_are_separate():
    first, second = Stack(), Stack()
    first.push("a")
    try:
        got = second.pop()
    except IndexError:
        got = None
    assert got is None, "Two stacks share their items: make the list in __init__"


@case('Generic')
def test_generic():
    assert Stack.__parameters__, "Stack has no type parameter: write class Stack[T] or class Stack(Generic[T])"
    Stack[int]()
    generic = [f for f in ns.values() if callable(f) and not isinstance(f, type) and getattr(f, "__type_params__", ())]
    assert generic or "TypeVar(" in code, "Write a function with a type variable, such as def longest[S: Sized](a: S, b: S) -> S"
