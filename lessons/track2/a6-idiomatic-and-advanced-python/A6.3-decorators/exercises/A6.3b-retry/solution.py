import functools
import time


def retry(times=3, delay=0.1, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    if attempt == times:
                        raise
                    print(f"attempt {attempt} failed: {exc}; retrying")
                    time.sleep(delay)
        return wrapper
    return decorator


calls = {"n": 0}


@retry(times=3, delay=0.1, exceptions=(IOError,))
def flaky_read():
    calls["n"] += 1
    if calls["n"] < 3:
        raise IOError("disk busy")
    return "data"


@retry(times=3, delay=0, exceptions=(IOError,))
def wrong_kind():
    raise ValueError("not retried")


if __name__ == "__main__":
    assert flaky_read() == "data" and calls["n"] == 3
    try:
        wrong_kind()
    except ValueError:
        print("ValueError passed straight through")
