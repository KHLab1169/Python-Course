# Timer context

Write it as a class and again with @contextmanager.

## Hints

- The class version stores perf_counter() in __enter__ and computes elapsed in __exit__.
- Return self from __enter__ so the block can read timer.elapsed afterwards.
- The @contextmanager version yields once: code before the yield is __enter__, code after (in finally) is __exit__.

## Explanation

Both versions follow the same protocol: set up, run the block, tear down. The class is better when callers need a result after the block, like t.elapsed. In the generator version the finally matters: without it an exception in the block would skip the print.
