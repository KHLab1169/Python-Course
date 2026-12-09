# Examples for A6.4

## Worked example: What __exit__ receives

__exit__ always runs, and it sees any exception raised in the block. Returning True suppresses it, which you should do only on purpose.

## Example 1: A transaction-style context manager class

On success `__exit__` received three Nones and committed. When the block raised, `__exit__` got the exception, restored the snapshot and returned False, so the ValueError still reached the caller. The balance is back to 70, not -430.

## Example 2: Generator-based managers and contextlib helpers

Each `@contextmanager` function does setup, yields, and cleans up in `finally`, so the working directory is restored even if the block fails. Two managers share one `with` line. `suppress` ignores one specific error, and `redirect_stdout` captures printed output.
