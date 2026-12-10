# Five utilities

Two decorators, two context managers and one generator utility.

## Hints

- Reuse what you wrote in 6.3 and 6.4: timed and retry, a Timer class and a directory-changing context manager.
- For the generator utility, chunked(items, size) is useful and easy to test.
- Put everything in one utilz.py with a short check under if __name__ == '__main__'.

## Explanation

Each utility does one job and has no hidden state, which keeps it easy to test. The decorators use functools.wraps and the context managers always clean up. chunked validates its size argument, because a size of 0 would otherwise loop forever.
