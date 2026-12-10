import functools


def shout(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper() + "!"
    return wrapper


@shout
def greet(name):
    """Return a greeting."""
    return f"hello {name}"


# @shout is the same as writing: greet = shout(greet)
print(greet("ada"))
print(greet.__name__, "-", greet.__doc__)


def make_counter():
    count = 0
    def counter():
        nonlocal count  # the closure keeps count alive between calls
        count += 1
        return count
    return counter

c = make_counter()
print(c(), c(), c())
