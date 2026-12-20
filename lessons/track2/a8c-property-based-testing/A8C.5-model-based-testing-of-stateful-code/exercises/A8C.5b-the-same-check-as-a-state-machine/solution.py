from hypothesis import strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule

from store import Store  # the store you are testing

KEYS = st.sampled_from([f"k{n}" for n in range(12)])


class StoreMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.store, self.model = Store(), {}

    @rule(key=KEYS, value=st.integers())
    def put(self, key, value):
        self.store.put(key, value)
        self.model[key] = value

    @rule(key=KEYS)
    def delete(self, key):
        assert self.store.delete(key) == (self.model.pop(key, None) is not None)

    @rule(key=KEYS)
    def get(self, key):
        assert self.store.get(key) == self.model.get(key)

    @invariant()
    def same_length(self):
        assert len(self.store) == len(self.model)


TestStore = StoreMachine.TestCase  # pytest finds and runs this
