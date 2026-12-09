# TDD katas

Red, green, refactor in tiny steps.

## Idea

**Test-driven development** (TDD) is a rhythm of tiny steps. **Red**: write a small test for the next piece of behaviour and watch it fail, which proves the test can fail and checks your expectation. **Green**: write the simplest code that makes it pass, even if it looks naive. **Refactor**: with all tests green, clean up the code and tests (names, duplication, structure), running the tests after each change. Then repeat with the next test.

The discipline pays off in design as much as in correctness. Writing the test first forces you to decide the interface (names, arguments, return values) from the caller's point of view. Small steps keep you close to working code, so a failure always points at the last few lines you wrote. And the growing test suite makes refactoring safe.

A **kata** is a small exercise practised repeatedly to build the habit: FizzBuzz, a string calculator, Roman numerals, a bowling score. The trick is choosing the **order** of tests: start with the simplest case, then add cases that force one new idea each. If a step feels big, write a smaller test.

## How

- Red: one small failing test; run it and see the failure message.
- Green: the simplest code that passes, even hard-coding.
- Refactor: improve with tests green; run them after every change.
- Order tests from simplest to more general; each should force one new idea.
- Commit at green; if stuck, delete the last test and take a smaller step.

## Common mistakes

**Writing many tests before any code.** You lose the tight feedback loop. One test at a time.

**Skipping the refactor step.** Code piles up special cases. Clean up while green.

**Steps too big.** If going green takes more than a few minutes, write a smaller test.

## Key points

- Red, green, refactor, in tiny steps.
- Tests first shape the interface from the caller's side.
- Order tests so each forces one new idea.
- Refactor only on green, running tests after each change.
