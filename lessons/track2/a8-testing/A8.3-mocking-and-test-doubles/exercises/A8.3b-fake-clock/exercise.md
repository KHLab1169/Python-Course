# Fake clock

Test time-dependent code by injecting a clock instead of patching datetime.

## Hints

- Code that calls datetime.now() directly is hard to test. Make the current time something the class receives instead.
- Add a clock parameter that defaults to datetime.now. Production code passes nothing; tests pass a fake.
- A fake clock can be a small class with __call__ returning a stored time and an advance(**kwargs) method that adds a timedelta.

## Explanation

Injecting the clock makes time an ordinary input: tests jump 30 minutes forward instantly and check the exact boundary, with no sleeping and no patching of datetime, which is awkward because it is a C type. The default argument keeps the real call site unchanged. Testing exactly at the limit is the important case, because that is where > and >= differ.

## Checklist

- Test time-dependent code by injecting a clock instead of patching datetime
- The class takes a clock that defaults to datetime.now, and tests pass a fake
- The boundary is tested exactly, with no sleeping and no patching of datetime
- The code is split into functions with clear names, and has no leftover debug prints
