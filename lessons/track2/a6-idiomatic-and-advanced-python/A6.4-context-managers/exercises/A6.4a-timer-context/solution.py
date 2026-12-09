import time
from contextlib import contextmanager


class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        self.elapsed = 0.0
        return self

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False  # never hide exceptions


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {(time.perf_counter() - start) * 1000:.2f} ms")


if __name__ == "__main__":
    with Timer() as t:
        sum(i * i for i in range(200_000))
    print(f"class Timer: {t.elapsed * 1000:.2f} ms")
    assert t.elapsed > 0

    with timer("generator timer"):
        sorted(range(200_000), reverse=True)
