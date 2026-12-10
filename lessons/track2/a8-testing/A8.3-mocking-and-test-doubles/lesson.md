# Mocking and test doubles

unittest.mock, patch, side effects, and designing for testability.

## Idea

Some code talks to things a test should not touch: email servers, payment APIs, the clock, the network. A **test double** stands in for the real thing. `unittest.mock.Mock` creates objects that accept any call, **record** how they were called, and return whatever you configure. Afterwards you assert on the interaction: `mailer.send.assert_called_once_with(to="ada@example.com", ...)`.

Configure behaviour with `return_value` (always return this) and `side_effect` (raise an exception, or return successive values from a list, or call a function). `create_autospec(RealClass)` or `Mock(spec=RealClass)` makes the mock reject methods the real class does not have, catching typos and outdated tests.

`patch("module.name")` temporarily replaces an object where it is **looked up**, which is the tricky part: if `shop.py` does `from emails import send`, you patch `shop.send`, not `emails.send`. Heavy patching is often a sign of hard-to-test design. The better fix is **dependency injection**: pass collaborators in as parameters (a mailer, a clock function), so tests can hand over a fake directly without patching anything.

## How

- `m = Mock()`; `m.method(...)` records calls; `m.method.return_value = x`; `m.method.side_effect = [a, b]` or an exception.
- Assertions: `assert_called_once_with(...)`, `assert_not_called()`, `call_count`, `call_args_list`.
- `Mock(spec=Cls)` / `create_autospec(Cls)` to forbid non-existent attributes.
- `with patch("where.it.is.used") as fake:` or `@patch(...)`; pytest's `monkeypatch.setattr` works too.
- Prefer injecting collaborators (`now=datetime.now`, `mailer=...`) over patching.

## Common mistakes

**Patching where a name is defined instead of where it is used.** The code under test keeps the original.

**Mocks without a spec.** Typos and renamed methods pass silently. Use `spec` or `create_autospec`.

**Mocking everything.** Tests then check your mocks, not your code. Mock only the boundaries.

## Key points

- Mocks stand in for slow or external collaborators and record interactions.
- `return_value` and `side_effect` script their behaviour; assert on the calls.
- Patch the name where it is looked up; spec mocks to catch typos.
- Dependency injection makes most patching unnecessary.
