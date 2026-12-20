# Model-based testing of stateful code

Test objects whose behaviour depends on history by running random sequences of operations against a simple model, by hand and with Hypothesis's state machines.

## Idea

Some bugs don't live in any single call. A cache that returns a stale value after a delete, a counter that is off after an overwrite, a container that loses an item when it grows: each needs a particular **sequence** of operations. Example tests rarely find these, because nobody thinks to write that exact sequence.

**Model-based testing** generates the sequences. Next to the real object, keep a **model**: the simplest thing that behaves correctly, usually a plain dict or list. Generate a random sequence of operations, apply each one to both, and after every step compare what they return and their observable state (length, contents). The first disagreement is a bug, and the sequence that led to it is the reproduction.

The generator needs the same care as before. Draw keys from a **small** set, so operations hit the same keys again: overwrites, deletes of existing keys, deletes of missing ones. Make sequences long enough, and the key set big enough, to reach states such as "more than eight items" if the code has a threshold there.

Hypothesis automates this with `RuleBasedStateMachine`: each `@rule` is an operation with strategies for its arguments, each `@invariant` is a check run after every step, and `@precondition` limits when a rule applies. Hypothesis runs many sequences and, on failure, shrinks the **sequence itself** to the shortest one that still fails, which is usually just two or three steps. Like other Hypothesis tests, state machines run on your computer; this lesson's autograded exercise builds the hand-rolled version.

## How

- Model: `model = {}` next to `store = make_store()`, both fresh for every sequence.
- Each step: pick an operation and a key from a small set; apply to both; `assert` the results match.
- After each step: compare `len(store)` with `len(model)`, and spot-check `get` for every key.
- Report the steps so far in the assertion message, so a failure reads as a reproduction recipe.
- Hypothesis: `class StoreMachine(RuleBasedStateMachine)` with `@rule(key=..., value=...)` methods and `@invariant()` checks; `TestStore = StoreMachine.TestCase` for pytest.

## Common mistakes

**Reusing one object across sequences.** State leaks from one run into the next and failures can't be reproduced. Make a fresh object and model for each sequence.

**Too many possible keys.** With a thousand keys, operations almost never revisit one, so overwrite and delete bugs stay hidden.

**Checking only at the end.** A bug can be hidden again by later steps. Compare after every operation.

**A model as complicated as the real thing.** The model must be obviously correct; usually that means a dict, a list or a counter.

## Key points

- Stateful bugs need sequences; generate them and compare with a simple model.
- A small key set makes operations collide, which is where the bugs are.
- Compare after every step and keep the steps for the report.
- Hypothesis's state machines generate, run and shrink sequences for you.
