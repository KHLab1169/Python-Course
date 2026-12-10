# Retry

@retry(times=3, delay=0.1, exceptions=(IOError,)) tested against a flaky function.

## Hints

- A decorator with arguments needs three layers: retry(...) returns a decorator, which returns a wrapper.
- Inside the wrapper, loop over attempts and catch only the exceptions you were given.
- On the last attempt, re-raise with a bare raise. Test with a function that fails twice using a counter, then succeeds.

## Explanation

retry(...) runs once at decoration time and returns the real decorator. Catching only the listed exceptions means bugs such as ValueError are not hidden by retries. A bare raise on the final attempt keeps the original traceback.
