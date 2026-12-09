import functools
import logging
import time

log = logging.getLogger(__name__)


def timed(func):
    """Log the duration of every call to func."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            log.info("%s took %.2f ms", func.__name__, elapsed_ms)
    return wrapper


@timed
def slow_sum(n):
    """Add the numbers below n the slow way."""
    total = 0
    for i in range(n):
        total += i
    return total


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    assert slow_sum(1_000_000) == 499999500000
    assert slow_sum.__name__ == "slow_sum"
    assert slow_sum.__doc__ == "Add the numbers below n the slow way."
