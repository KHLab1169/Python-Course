# --- stack.py ---
class StackEmpty(Exception):
    """Raised when popping or peeking an empty stack."""


class StackFull(Exception):
    """Raised when pushing onto a stack that is at capacity."""


class LifoStack:
    def __init__(self, capacity=None):
        if capacity is not None and capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._items = []
        self.capacity = capacity

    def push(self, item):
        if self.capacity is not None and len(self._items) >= self.capacity:
            raise StackFull(f"stack is full ({self.capacity} items)")
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise StackEmpty("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise StackEmpty("peek at empty stack")
        return self._items[-1]

    def is_empty(self):
        return not self._items

    def __len__(self):
        return len(self._items)


# --- test_stack.py ---
import pytest

from stack import LifoStack, StackEmpty, StackFull


def test_new_stack_is_empty():
    s = LifoStack()
    assert s.is_empty()
    assert len(s) == 0


def test_pop_empty_raises():
    with pytest.raises(StackEmpty):
        LifoStack().pop()


def test_peek_empty_raises():
    with pytest.raises(StackEmpty):
        LifoStack().peek()


def test_push_then_pop_returns_same_item():
    s = LifoStack()
    s.push("a")
    assert s.pop() == "a"
    assert s.is_empty()


def test_last_in_first_out_order():
    s = LifoStack()
    for item in [1, 2, 3]:
        s.push(item)
    assert [s.pop(), s.pop(), s.pop()] == [3, 2, 1]


def test_peek_does_not_remove():
    s = LifoStack()
    s.push(42)
    assert s.peek() == 42
    assert len(s) == 1


def test_push_beyond_capacity_raises():
    s = LifoStack(capacity=2)
    s.push(1)
    s.push(2)
    with pytest.raises(StackFull):
        s.push(3)
    assert len(s) == 2  # the failed push changed nothing


def test_invalid_capacity_rejected():
    with pytest.raises(ValueError):
        LifoStack(capacity=0)
