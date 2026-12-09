import functools

def counted(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

def careless(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

@counted
def greet(name, punctuation="!"):
    """Return a greeting."""
    return f"Hello, {name}{punctuation}"

@careless
def farewell(name):
    """Return a goodbye."""
    return f"Bye, {name}"

print(greet("Ada"), greet("Ben", punctuation="?"), "| calls:", greet.calls)
print(greet.__name__, "|", greet.__doc__)
print(farewell.__name__, "|", farewell.__doc__, "- metadata lost without wraps")