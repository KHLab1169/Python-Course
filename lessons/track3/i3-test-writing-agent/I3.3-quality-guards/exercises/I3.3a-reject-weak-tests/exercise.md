# Reject weak tests

Use ast to reject tests with no assertions, tests that only assert True, and duplicate test names.

Name the function `check_test_source(source)`. It returns a list of problems, each naming the test it is about; an empty list means the tests may be written.

## Hints

- Parse the source with ast.parse and report a syntax error with its line number instead of crashing.
- For each function named test*, look for ast.Assert nodes or a with pytest.raises(...) block. Flag functions with neither, assertions on a truthy constant, and comparisons where every side is a constant.
- Track names you have seen to catch duplicate test names, because the second definition silently replaces the first. Plug the checker into ToolBox through its guard argument.

## Explanation

Models under pressure to raise coverage will happily write tests that call code without checking it, and coverage cannot tell the difference. A few ast checks catch the worst cases before the file is written, and the error goes back to the model so it can fix the test. A common mistake is treating pytest.raises blocks as assertion-free; they are real checks, so the guard accepts them.

## Checklist

- Use ast to reject tests with no assertions, tests that only assert True, and duplicate test names
- Tests with no assertion, an assertion on a constant, and duplicate names are each refused with a reason
- Source that doesn't parse gives the line number instead of a crash
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
