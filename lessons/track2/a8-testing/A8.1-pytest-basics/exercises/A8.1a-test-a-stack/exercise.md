# Test a stack

Write 8 tests for a Stack class covering empty, overflow and ordering.

Put the class in `stack.py`: `Stack(capacity=None)` with `push`, `pop`, `peek` and `len()`. It raises your own `StackEmpty` and `StackFull`.

## Hints

- List the behaviours before writing code: a new stack is empty, popping or peeking an empty stack fails, items come out in reverse order, and a stack with a capacity refuses one push too many.
- Give each failure its own exception class (StackEmpty, StackFull) so tests can name exactly what they expect inside pytest.raises.
- One behaviour per test, named as a sentence. For overflow, also assert that the failed push left the length unchanged.

## Explanation

Each test checks one behaviour and is named for it, so a failure tells you what broke without reading the code. Custom exceptions make the tests precise: a bare pytest.raises(Exception) would also pass on a typo that raises NameError. A common miss is testing only the happy path; the empty and full cases are where stacks usually break.

## Checklist

- Write 8 tests for a Stack class covering empty, overflow and ordering
- Each of the 8 tests checks one behaviour and is named as a sentence
- Failures use their own exceptions (StackEmpty, StackFull) in pytest.raises, and a refused push leaves the length unchanged
- The code is split into functions with clear names, and has no leftover debug prints
