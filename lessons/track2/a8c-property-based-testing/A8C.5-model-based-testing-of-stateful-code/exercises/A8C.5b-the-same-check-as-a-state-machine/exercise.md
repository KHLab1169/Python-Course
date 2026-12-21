# The same check as a state machine

Rewrite your check from A8C.5a as a Hypothesis state machine, and run it with pytest on your computer against your own Store class (pip install hypothesis pytest).

- A class that inherits from RuleBasedStateMachine, keeping a real store and a dict model.
- A @rule for each operation (put, get, delete), drawing keys from a small set with st.sampled_from.
- An @invariant that compares the lengths after every step.
- TestStore = YourMachine.TestCase at the end, so pytest runs it.

Then break your Store on purpose in one of the four ways from A8C.5a, and look at the sequence Hypothesis reports. The basic checks here look at the shape of your code; the checklist covers running it.

## Hints

- from hypothesis.stateful import RuleBasedStateMachine, rule, invariant.
- In __init__, call super().__init__() before creating the store and the model.
- KEYS = st.sampled_from([f"k{n}" for n in range(12)]) can be shared by every rule.

## Explanation

The state machine says the same thing as your hand-rolled check, with less code: the rules are the operations, the invariant is the per-step comparison, and Hypothesis provides the sequences, the reporting and, above all, the shrinking. A failure that took 30 random steps comes back as the two or three that matter.

## Checklist

- The state machine runs under pytest and passes against your correct Store
- With one of the four bugs from A8C.5a put into your Store, it fails and reports a short sequence of steps
- The model is a plain dict, and keys come from a small set
