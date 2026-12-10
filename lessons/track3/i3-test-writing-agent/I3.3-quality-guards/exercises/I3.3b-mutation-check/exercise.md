# Mutation check

Write a small mutation tester that flips operators in the module and checks the generated tests fail.

## Hints

- Walk the module's AST and collect every arithmetic operator, comparison and and/or you know how to swap, such as + to -, < to >=, == to !=.
- Make one mutant per site by parsing the source again, changing only that node, and turning it back into code with ast.unparse.
- For each mutant, overwrite the module in a temporary copy of the project and run pytest -x. A failing run means the tests killed the mutant. The score is killed divided by total; list the survivors.

## Explanation

Coverage says a line ran; mutation testing says the tests would notice if that line were wrong, which is the question you actually care about. Re-parsing for each mutant keeps every mutant to exactly one change. This is a teaching-sized version of tools like mutmut: it only swaps operators and runs the whole suite per mutant. A common mistake is leaving bytecode caching on, so Python imports a stale compiled copy of the original module and every mutant appears to survive.

## Checklist

- Write a small mutation tester that flips operators in the module and checks the generated tests fail
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
