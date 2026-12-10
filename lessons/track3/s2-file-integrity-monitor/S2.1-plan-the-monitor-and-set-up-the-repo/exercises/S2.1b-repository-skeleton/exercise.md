# Repository skeleton

Create the repo with a src layout, a console command, a sample folder to protect, and one passing test.

## Hints

- Use the same src layout as the other projects, with the policy file and a small sample_protected folder at the root.
- Put watchdog in an optional dependency group ([project.optional-dependencies]) so the core tool installs without it.
- Include a cache folder in the sample files that the policy ignores, so tests can prove ignoring works.

## Explanation

The optional extra keeps the install light for people who only run scheduled checks. The sample folder mirrors a real layout (configuration you care about, web files, and a noisy cache), which gives every later test something meaningful to assert. The smoke test loading the real policy.toml catches typos in the shipped example, an easy thing to break unnoticed.

## Checklist

- Create the repo with a src layout, a console command, a sample folder to protect, and one passing test
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
