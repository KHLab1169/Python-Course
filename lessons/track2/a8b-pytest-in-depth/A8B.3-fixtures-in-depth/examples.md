# Examples for A8B.3

## Worked example: A factory fixture and the order of teardown

The `make_order` factory made two orders in one test and three in the next, from one fixture. Teardown ran after each test, in reverse: the orders were deleted before the shop that held them was closed, and the shop was closed only once, at the end, because it is module-scoped.

## Example 1: ScopeMismatch, and a conftest.py lower down that overrides a fixture

The session-scoped `cache_dir` asked for the function-scoped `tmp_path`, so pytest refused with ScopeMismatch; `tmp_path_factory` is the session-scoped way to get a folder. In the second run, `tests/api/conftest.py` overrode `user` for the tests in its folder, and its version asked for the outer `user` by name to build on it.
