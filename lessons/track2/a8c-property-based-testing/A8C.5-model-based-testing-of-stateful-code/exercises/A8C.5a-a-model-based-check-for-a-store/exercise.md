# A model-based check for a store

A key-value store has put(key, value), get(key) (the value, or None if the key isn't there), delete(key) (True if the key was there, False if not, and never an error) and len(store).

Write check_store(make_store). make_store() returns a new, empty store. Run many random sequences of operations, each on a fresh store, apply every operation to a plain dict as well, and raise AssertionError as soon as the store and the dict disagree. For a correct store, return without raising.

Your check runs against a correct store and four broken ones: one that crashes when deleting a missing key, one whose length counts overwrites, one that returns an old value after a delete, and one that loses a key when it grows past eight items. Use random.Random with a fixed seed.

## Hints

- For each sequence: store = make_store(), model = {}. Then repeat: pick an operation and a key, apply it to both, and compare.
- Draw keys from a small set, about a dozen: small enough that operations hit the same keys again, big enough to get past eight items. Sequences of up to 40 steps reach that.
- After every step, compare len(store) with len(model), and get(k) with model.get(k) for every key. Keep a list of the steps, and put it in your assertion messages.

## Explanation

None of these bugs shows in a single call: each needs a particular history, such as put, delete, get on one key, or nine different puts. Random sequences against a model find all of them without you guessing the history in advance, and comparing after every step catches a bug before later steps can hide it. The key set is the main design choice: too big and keys never repeat, too small and the store never grows.
