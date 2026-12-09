# The exceptional zen and warnings

Asking forgiveness instead of permission (try first, handle failure) versus checking first, and issuing warnings with the warnings module.

## Idea

There are two styles of dealing with things that might fail. **Look before you leap** (LBYL) checks first: `if key in d: value = d[key]`. **Easier to ask forgiveness than permission** (EAFP) just tries and handles the failure: `try: value = d[key] except KeyError: ...`. Python code leans towards EAFP, for good reasons.

EAFP does the work once instead of twice (checking and then doing), it avoids race conditions (a file can be deleted between checking that it exists and opening it), and it handles cases your check forgot (a string can fail to convert to a number in more ways than `isdigit` knows about). LBYL is still the right choice when failure is common and cheap to test, or when the check makes the code clearer.

**Warnings** sit between silence and an exception. `warnings.warn("message")` prints a notice but lets the program continue. They are used to tell people about things that still work but should change, like a function that will be removed in the next version (`DeprecationWarning`). The warnings module can also filter them: ignore some, or turn others into errors while testing.

## How

- LBYL: `if condition: do_it()`. EAFP: `try: do_it() except SpecificError: recover()`.
- Prefer EAFP for conversions, file access and dictionary lookups where failure is unusual.
- Prefer LBYL when failure is common or the check is clearer (`if not items:`).
- `warnings.warn("text", DeprecationWarning)` issues a warning without stopping.
- `warnings.simplefilter("error")` turns warnings into exceptions (useful in tests); `"ignore"` hides them.

## Common mistakes

**Checking for every possible problem in advance.** You will miss some. Try the operation and catch the specific error.

**Using exceptions for normal control flow everywhere.** If a missing key is the usual case, `d.get(key, default)` is clearer than try/except.

**Ignoring warnings.** A DeprecationWarning today is an error after the next upgrade. Fix them when they appear.

## Key points

- EAFP (try, then handle) is the usual Python style; LBYL (check first) fits common, cheap checks.
- EAFP avoids double work, race conditions and checks that miss cases.
- `warnings.warn` reports a problem without stopping the program.
- Warning filters can hide warnings or turn them into errors.
