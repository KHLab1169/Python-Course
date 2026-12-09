import os
from contextlib import contextmanager


@contextmanager
def safe_chdir(path):
    yield
