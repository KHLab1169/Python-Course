import functools

def retry(times=3, exceptions=(Exception,)):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as error:
                    print(f"  attempt {attempt} failed: {error}")
            raise RuntimeError(f"{func.__name__} failed after {times} attempts")
        return wrapper
    return decorator

responses = iter([ConnectionError("timeout"), ConnectionError("reset"), "200 OK"])

@retry(times=3, exceptions=(ConnectionError,))
def fetch():
    result = next(responses)
    if isinstance(result, Exception):
        raise result
    return result

print(fetch())

@retry(times=2, exceptions=(ConnectionError,))
def always_down():
    raise ConnectionError("no route")

try:
    always_down()
except RuntimeError as error:
    print("RuntimeError:", error)