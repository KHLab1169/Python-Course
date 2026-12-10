# Other interesting modules

A tour of argparse, collections, itertools, datetime, logging and statistics, with one small use of each.

## Idea

The standard library is large, and a few modules repay learning early because they replace code you would otherwise write by hand. **collections** offers `Counter` (counts things), `defaultdict` (a dictionary that creates missing values for you) and `namedtuple` (a tuple with named fields). **itertools** has building blocks for loops: `combinations`, `permutations`, `product`, `groupby`, `chain` and more.

**argparse** turns command-line arguments into a tidy object, checks types, and writes `--help` text automatically. **logging** replaces scattered `print` statements with messages that have levels (DEBUG, INFO, WARNING, ERROR), timestamps and destinations you can switch without editing code. **statistics** gives mean, median, mode and standard deviation without installing anything.

Knowing these exist is half the battle. When you catch yourself writing a counting loop, a nested loop over pairs, or a pile of `print` debug lines, check whether one of these modules already does it.

## How

- `Counter(items).most_common(n)`; `defaultdict(list)` appends without checking for the key; `namedtuple("Point", "x y")`.
- `itertools.combinations(items, 2)` (pairs, order ignored), `permutations`, `product`, `groupby` (on sorted data), `chain`, `islice`.
- `argparse.ArgumentParser`; `add_argument("name")`, `add_argument("--count", type=int, default=1)`; `parse_args()`.
- `logging.basicConfig(level=logging.INFO, format=...)`; `logging.info(...)`, `logging.warning(...)`.
- `statistics.mean`, `median`, `mode`, `stdev`, `quantiles`.

## Common mistakes

**Using `groupby` on unsorted data.** It only groups items that are next to each other. Sort by the same key first.

**Leaving debug prints everywhere.** Use `logging.debug` and switch the level instead of deleting lines.

**Parsing `sys.argv` by hand for several options.** argparse handles types, defaults, errors and help text for you.

**Calling `statistics.mode` on data with no single most common value.** Since Python 3.8 it returns the first one found; use `multimode` to see all ties.

## Key points

- `Counter`, `defaultdict` and `namedtuple` replace common hand-written patterns.
- `itertools` builds pairs, combinations, groups and chains for loops.
- `argparse` turns command-line arguments into a checked object with help text.
- `logging` gives levelled, configurable messages; `statistics` gives mean, median and more.
