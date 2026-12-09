import contextlib
import io
import os
import tempfile
import time

@contextlib.contextmanager
def timed(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {'fast' if time.perf_counter() - start < 0.5 else 'slow'}")

@contextlib.contextmanager
def working_in(path):
    old = os.getcwd()
    os.chdir(path)
    try:
        yield path
    finally:
        os.chdir(old)

with timed("sum of squares"):
    total = sum(i * i for i in range(100_000))

start_dir = os.getcwd()
with tempfile.TemporaryDirectory() as tmp, working_in(tmp):
    print("inside a temp folder:", os.getcwd() != start_dir)
print("back where we were:", os.getcwd() == start_dir)

with contextlib.suppress(FileNotFoundError):
    os.remove("does-not-exist.txt")
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    print("captured, not shown")
print("buffer holds:", repr(buffer.getvalue()))