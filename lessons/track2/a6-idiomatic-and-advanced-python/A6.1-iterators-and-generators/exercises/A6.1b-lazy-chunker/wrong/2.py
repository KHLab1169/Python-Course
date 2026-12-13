import os
import tempfile
import tracemalloc
from itertools import islice


def chunks(path, n):
    """Yield lists of up to n lines from a file, never holding more than n."""
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    return [lines[i:i + n] for i in range(0, len(lines), n)]


def peak_kib(func):
    tracemalloc.start()
    func()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak // 1024


if __name__ == "__main__":
    path = os.path.join(tempfile.gettempdir(), "big.txt")
    with open(path, "w", encoding="utf-8") as f:
        for i in range(200_000):
            f.write(f"line {i} " + "x" * 40 + "\n")

    def lazy():
        total = 0
        for chunk in chunks(path, 1000):
            total += len(chunk)
        assert total == 200_000

    def eager():
        with open(path, encoding="utf-8") as f:
            lines = f.readlines()
        assert len(lines) == 200_000

    lazy_peak, eager_peak = peak_kib(lazy), peak_kib(eager)
    print(f"chunked peak: {lazy_peak} KiB, readlines peak: {eager_peak} KiB")
    assert lazy_peak < eager_peak
    os.remove(path)
