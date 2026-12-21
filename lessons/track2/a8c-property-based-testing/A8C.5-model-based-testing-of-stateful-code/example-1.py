from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule, run_state_machine_as_test


class Tally:
    def __init__(self):
        self.total = 0

    def add(self, amount):
        self.total += amount if amount < 3 else amount - 1  # bug for amounts of 3 or more


class TallyMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.real, self.model = Tally(), 0

    @rule(amount=st.integers(min_value=0, max_value=5))
    def add(self, amount):
        self.real.add(amount)
        self.model += amount

    @invariant()
    def totals_agree(self):
        assert self.real.total == self.model


try:
    run_state_machine_as_test(TallyMachine)
except AssertionError as error:
    print("Hypothesis found a failing sequence, shrunk to:")
    print("\n".join(note for note in error.__notes__ if note.startswith("state.")))
