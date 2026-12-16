# Tests and types

Keep coverage and strict typing green as you go.

## Hints

- Test at two levels: fast unit tests of the pure rules (parametrize over every allowed and forbidden transition), and a few API tests of whole flows.
- Use a fixture with a fresh database per test via dependency_overrides, as in 10.Pc. Measure coverage with pytest-cov and read the missing lines, not just the percentage.
- Run mypy --strict on the app and the tests. Annotate fixtures and helpers fully; when you need a value of unknown type from JSON, assign it to an annotated variable.

## Explanation

Parametrizing over the ALLOWED table means a new status automatically gets tested, and the forbidden list documents the rules a reader most needs to know. Unit tests carry most of the logic; API tests prove the wiring. mypy --strict on tests sounds excessive but catches real bugs, such as a helper that returns Any from JSON and hides a wrong type.

## Checklist

- Keep coverage and strict typing green as you go
- Pure rules are unit-tested over every allowed and forbidden case, with a few API tests of whole flows
- Coverage and mypy --strict stay green, checked on every change
- The code is split into functions with clear names, and has no leftover debug prints
