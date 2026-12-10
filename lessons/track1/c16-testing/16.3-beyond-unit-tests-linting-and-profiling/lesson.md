# Beyond unit tests: linting and profiling

Checking style and common mistakes with a linter, and finding slow spots with cProfile and timeit.

## Idea

Tests check that code does the right thing. Two other tools check how it is written and how fast it runs. A **linter** reads your code without running it and points out likely bugs and style problems: unused imports, undefined names, comparisons like `== None`, mutable default arguments. Modern projects use **ruff** (very fast, `pip install ruff`); older ones use flake8 or pylint. Running a linter catches many bugs before you even run the program.

When a program is slow, the worst move is to guess where the time goes. A **profiler** measures it. `cProfile` runs your program and reports, for each function, how many times it was called and how much time it took. Almost always, one small part of the code uses most of the time; optimise that and leave the rest clear and simple.

For comparing two small ways of doing the same thing, **timeit** runs a snippet many times and reports the total, smoothing out noise. Use it to settle "is a set faster than a list here?" with numbers instead of opinions.

## How

- `ruff check file.py` (or `flake8`, `pylint`) reports problems with file, line and a rule code.
- Many linter fixes are automatic: `ruff check --fix`.
- `python -m cProfile -s cumulative program.py` profiles a whole program; `cProfile.run("main()")` profiles one call.
- Read the profile from the top: `ncalls` (how often), `cumtime` (time including what it calls).
- `timeit.timeit("code", setup="...", number=10_000)` times a snippet; compare results, not single runs.
- Measure first, optimise the hot spot, measure again.

## Common mistakes

**Optimising without measuring.** The slow part is rarely where you guess. Profile first.

**Timing something once.** One run is noisy. timeit repeats it many times.

**Ignoring linter warnings.** Many are real bugs, like undefined names that only crash when that line finally runs.

**Making code unreadable for a tiny gain.** Clear code is worth more than a 2% speed-up outside the hot spot.

## Key points

- Linters find likely bugs and style problems without running the code.
- Profilers measure where time really goes; optimise only the hot spot.
- timeit compares small snippets reliably by repeating them.
- Measure, change, measure again.
