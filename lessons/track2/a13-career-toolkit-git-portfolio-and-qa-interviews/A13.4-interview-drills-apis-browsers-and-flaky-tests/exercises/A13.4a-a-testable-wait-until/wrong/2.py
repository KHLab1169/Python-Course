import time


def wait_until(condition, timeout=5.0, interval=0.5, clock=time.monotonic, sleep=time.sleep):
    """Call condition() until it returns something truthy; return that value or raise TimeoutError."""
    start = clock()
    while True:
        try:
            value = condition()
        except Exception:
            value = None
        if value:
            return value
        if clock() - start >= timeout:
            raise TimeoutError(f"condition not met after {timeout} s")
        sleep(interval)
