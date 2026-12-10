# Blocks and if statements

Indentation as structure, truthy and falsy values, if, else and elif, nested blocks, and the conditional expression.

## Idea

So far every line of a program ran, one after another. An **if statement** lets a program choose: run some lines only when a condition is true. The lines that belong to the `if` form a **block**, and Python knows where a block starts and ends from the **indentation**, not from brackets. Every line indented under `if condition:` belongs to it; the first line back at the outer level is outside.

`elif` ("else if") adds more conditions to check in order, and `else` catches everything that matched none of them. Python checks the conditions from top to bottom and runs **only the first** block whose condition is true, then skips the rest. That means the order of the branches matters: put the most specific case first.

A condition does not have to be `True` or `False`. Any value can be tested, and Python treats some values as **falsy**: `False`, `None`, `0`, `0.0`, empty strings, empty lists, empty dictionaries. Everything else is **truthy**. So `if name:` means "if the name is not empty", and `if items:` means "if there is at least one item".

## How

- `if condition:` then an indented block (use 4 spaces). The colon is required.
- `elif other:` checks another condition only if the earlier ones were false. Add as many as you need.
- `else:` runs when nothing above matched. It is optional.
- Falsy values: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`. Everything else is truthy.
- Blocks can nest: an `if` inside another `if` is indented one level further.
- The conditional expression picks one of two values in one line: `label = "even" if n % 2 == 0 else "odd"`.

## Common mistakes

**Forgetting the colon or the indentation.** `if x > 3` without `:` is a SyntaxError; an unindented line after it raises an IndentationError.

**Mixing tabs and spaces.** Python refuses inconsistent indentation. Set your editor to insert 4 spaces for Tab.

**Checks in the wrong order.** A broad condition first (`>= 70` before `>= 90`) catches everything. Put the most specific test first.

**Writing `if x == True:`.** Just write `if x:`. And `if len(items) > 0:` is simply `if items:`.

## Key points

- Indentation defines blocks; every line of a block is indented the same amount.
- `if`, `elif`, `else`: only the first true branch runs, so order matters.
- Empty and zero values are falsy; everything else is truthy.
- `a if condition else b` chooses a value in one expression.
