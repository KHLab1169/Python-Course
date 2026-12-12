# Audit and plan

Read the inherited suite in the worked example, and the booking library it tests. Write an audit: one entry per problem, giving where it is, its cause, what it costs (slow feedback, false alarms, or bugs it can miss) and the fix. Find at least six problems, including one place where the library already offers what the tests need.

End with the order you'll fix them in, chosen so the suite keeps passing after every step.

## Hints

- Run the suite three ways and compare: all of it; test_free_rooms alone by its node id; and in reverse or random order (pytest-randomly).
- Time it with --durations=5: where do the seconds go, and is any of that time spent testing anything?
- Look at book's parameters and Calendar's constructor. What could the tests pass in that they currently don't?
- Look for what the tests don't check, too: the bookings.json round trip only works because test_save ran first, and test_save asserts nothing.

## Explanation

The problems fall into the chapter's categories: shared state (the module-level calendar), the real date, a file in the working folder, a slow dependency, copy-pasted setup and one-row-per-test cases. The most useful find is that Calendar already accepts notify and book accepts today, so the slowest and the most fragile problems are fixed in the tests alone. Ordering the work so the suite stays green means each step can be committed and reviewed on its own.

## Checklist

- At least six problems, each with location, cause, cost and fix
- The order dependence is shown by running test_free_rooms alone
- The audit notes that Calendar accepts notify and book accepts today
- The audit notes what isn't checked (test_save asserts nothing; test_load depends on it)
- An order of work that keeps the suite passing after every step
