# Fast, slow and network tiers

A small library converts currencies: convert(amount, rate) rounds to cents, parse_rates(text) reads lines like "EUR 0.92", and fetch_rates(url) downloads that text. Write the library and a suite in tests/ with at least six tests: some fast, one slow test that checks convert over a large range of amounts, and one network test for fetch_rates.

Register the markers slow and network in pyproject.toml, turn on --strict-markers, set testpaths, and make a plain pytest run only the fast tier. Then show the commands for each tier.

## Hints

- addopts = "--strict-markers -m 'not slow and not network'" makes the fast tier the default; pytest -m slow on the command line replaces that -m, because later options win.
- Mark the network test and also skip it when there is no connection, or when an environment variable such as OFFLINE=1 is set: skipif with a reason.
- Put the three commands in a short README.md (or as comments in pyproject.toml), so the next person knows them.

## Explanation

A plain pytest now runs only the fast tests, so running them after every change costs nothing, while -m slow and -m network run the other tiers on purpose (CI runs all three). --strict-markers guards the tiers: a misspelt marker would otherwise put a slow test in the fast tier. The skipif keeps the network test from failing on a train with no signal, and its reason says why.

## Checklist

- slow and network are registered in pyproject.toml, with descriptions
- addopts has --strict-markers, and a plain pytest runs only the fast tier
- testpaths points at tests/
- At least six tests; one marked slow and one marked network, which skips when offline
- The README (or comments) list the command for each tier
