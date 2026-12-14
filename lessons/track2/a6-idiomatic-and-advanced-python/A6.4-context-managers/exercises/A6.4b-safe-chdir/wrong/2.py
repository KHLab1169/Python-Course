import os
import tempfile
from contextlib import contextmanager


@contextmanager
def safe_chdir(path):
    os.chdir(path)
    old = os.getcwd()
    try:
        yield path
    finally:
        os.chdir(old)


if __name__ == "__main__":
    start = os.getcwd()
    target = tempfile.mkdtemp()

    with safe_chdir(target):
        assert os.path.samefile(os.getcwd(), target)

    try:
        with safe_chdir(target):
            raise RuntimeError("boom")
    except RuntimeError:
        pass

    assert os.getcwd() == start
    print("directory restored:", os.getcwd() == start)
