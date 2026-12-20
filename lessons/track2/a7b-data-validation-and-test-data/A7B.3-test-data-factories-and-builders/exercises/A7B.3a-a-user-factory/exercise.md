# A user factory

The starter has a frozen, validating User dataclass with id, name, email, age and role. Write a factory for tests:

- make_user(**overrides) returns a valid User. With no arguments: id from a counter starting at 1, name "user" plus that number, age 30, role "member".
- The default email is made from the name: lower-case, spaces turned into dots, then a dot, the number and "@example.com". make_user(name="Ana Lima") gets "ana.lima.7@example.com" if it is the seventh user. An email given as an override is used as it is.
- Any field can be overridden. An unknown name, such as rol="admin", raises TypeError naming it.
- make_users(count, **overrides) returns a list of count users, all with the same overrides.

Every user must have a different id and email, even when tests override the name.

## Hints

- itertools.count(1) at module level, and n = next(_ids) inside make_user.
- Check set(overrides) - {"id", "name", "email", "age", "role"} before using any value.
- Work out the name first (the override or the default), build the email from it, then values.update(overrides). Create the object with User(**values), so it is validated.

## Explanation

Defaults make every test one line; overrides make each test say exactly what it depends on. The counter stops users colliding when a test makes several, and putting the number in the email keeps emails unique even when tests share a name. Refusing unknown overrides is what makes a typo fail the test instead of silently testing a member. Building through User(**values) means an override that breaks validation fails right away.
