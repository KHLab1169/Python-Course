# Examples for A7.P

## Worked example: Turning strict mode on for the whole project

Putting the settings in pyproject.toml means the editor, CI and pre-commit all run the same check. Overrides should be narrow so the rest stays strict.

## Example 1: Strict settings with a gradual path

New and converted code is held to strict mode at once, while one legacy module and one untyped dependency get narrow, named exceptions. Each override is a to-do item you can remove later, instead of weakening the rules for the whole project.

## Example 2: Before and after: the kinds of changes strict typing asks for

The old version returned `Member | None`, so mypy would flag every caller that used `.name` directly. Instead of adding None checks everywhere, the design changed: an unknown id raises a specific exception, so the return type is simply `Member`. That is often the best answer to a type error.
