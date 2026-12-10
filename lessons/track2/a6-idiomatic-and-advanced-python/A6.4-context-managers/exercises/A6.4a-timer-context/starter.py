import time
from contextlib import contextmanager


class Timer:
    pass


@contextmanager
def timer(label):
    yield
