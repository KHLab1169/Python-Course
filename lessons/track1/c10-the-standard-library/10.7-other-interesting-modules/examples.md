# Examples for 10.7

## Worked example: A quick tour of five modules

Each of these modules could fill a lesson of its own. The point here is knowing they exist, so you look for them before writing something by hand.

## Example 1: collections and itertools

`Counter` replaces a counting loop, `defaultdict(list)` removes the "is the key there yet?" check, and the namedtuple prints with field names. `combinations` lists every match-up once, and `groupby` groups neighbouring rows with the same key (so the data must be sorted by that key).

## Example 2: argparse, logging and statistics

`parse_args` is given a list here so the example runs; normally it reads the real command line. argparse converted every value to a float and renamed `--pass-mark` to `args.pass_mark`. Logging adds a level to each message, and the threshold can be changed in one place.
