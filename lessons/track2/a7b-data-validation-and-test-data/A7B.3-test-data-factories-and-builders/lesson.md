# Test data: factories and builders

Make valid test objects with one line, override only what a test cares about, and stop copy-pasting dictionaries between tests.

## Idea

Once objects validate themselves, tests need valid ones to work with. The first attempt is usually a dictionary or constructor call copied into every test: `User(id=1, name="Ana", email="ana@example.com", age=30, role="member")`. It works until the class gains a field, and then fifty tests break at once, none of them because of what they were testing. Worse, a reader can't tell which of those values matter to the test and which are just filler.

A **factory** fixes both. `make_user()` returns a valid user with sensible defaults; `make_user(role="admin")` overrides just the field the test is about. The test now says exactly what it depends on, and when the class changes, one function changes. Two refinements make factories reliable: a **sequence** (a counter) gives every object a unique id and email, so tests that create several never collide, and **rejecting unknown overrides** catches typos like `make_user(rol="admin")`, which would otherwise create a member and make the test pass for the wrong reason.

For objects built in steps, such as an order with several items, a **builder** reads better than a factory with a dozen keyword arguments: `OrderBuilder().for_customer("ana").with_item("A-1", 2).build()`. Each `with_...` method records something and returns the builder, so calls chain; `build()` makes the real, validated object at the end. Libraries such as factory_boy and polyfactory package these patterns, but the plain-Python versions are short and show what the libraries do.

Test data should still look like real data. A factory that produces valid but unrealistic values everywhere can hide bugs that only appear with, say, long names or non-ASCII characters; that is where the property-based testing of A08C comes in.

## How

- `def make_user(**overrides):` builds a dict of defaults, checks `set(overrides) - set(defaults)`, updates, and returns `User(**values)`.
- Sequence: `itertools.count(1)` at module level, `n = next(counter)`, then use `n` in the id and the email.
- Derived defaults: compute the email from the name only if the test didn't override it.
- Builder: keep state in attributes, `return self` from every `with_...` method, and create the object in `build()`.
- `build()` copies lists into tuples, so building twice gives independent objects.

## Common mistakes

**Hard-coded ids.** Two users with id 1 collide in any test that stores both.

**Silently accepting unknown overrides.** A typo makes the override do nothing, and the test still passes.

**Factories that skip validation.** If the factory can build an invalid object, it hides the very bugs validation exists to catch. Build through the real constructor.

**Builders that share a mutable list.** Building twice, or reusing a builder in two tests, makes the objects share items.

## Key points

- A factory gives valid defaults; tests override only what they care about.
- A sequence keeps ids and emails unique.
- Reject unknown overrides, so typos fail loudly.
- Builders chain `with_...` calls and validate in `build()`.
