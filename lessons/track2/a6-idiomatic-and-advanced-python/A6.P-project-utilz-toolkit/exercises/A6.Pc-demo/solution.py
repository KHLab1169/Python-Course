# demo.py: run next to utilz.py
import logging
import os
import tempfile

from utilz import Timer, chunked, retry, timed, working_dir

logging.basicConfig(level=logging.INFO, format="%(name)s: %(message)s")


@timed
def build_squares(n):
    return [i * i for i in range(n)]


attempts = 0


@retry(times=3, delay=0.05, exceptions=(ConnectionError,))
def fetch():
    global attempts
    attempts += 1
    if attempts < 2:
        raise ConnectionError("server not ready")
    return "payload"


if __name__ == "__main__":
    build_squares(300_000)
    print("retry result:", fetch(), "after", attempts, "attempts")

    with Timer() as t:
        sorted(range(500_000), key=lambda x: -x)
    print(f"Timer: sorting took {t.elapsed * 1000:.1f} ms")

    with working_dir(tempfile.gettempdir()):
        print("working_dir: now in", os.getcwd())
    print("working_dir: back in", os.path.basename(os.getcwd()))

    print("chunked:", list(chunked(range(10), 4)))
