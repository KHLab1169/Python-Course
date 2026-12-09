# Annotate a module

Annotate every function in the library project with precise types.

## Hints

- Start at the data: give every dataclass field a type, then each method's parameters and return value.
- Use date | None for a value that may be missing, and dict[str, Book] rather than a bare dict.
- A method that only changes state returns None. Say so with -> None, then run mypy --strict to find what you missed.

## Explanation

Every public signature now states what goes in and comes out, so mypy can check callers. find_loan returns Loan | None, which forces callers to handle the missing case before using .due. The common mistake is annotating parameters but leaving return types off, which strict mode reports.

## Checklist

- Annotate every function in the library project with precise types
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
