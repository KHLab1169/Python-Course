import warnings


def new_function(x):
    return x * 2


def old_function(x):
    warnings.warn("old_function is deprecated; use new_function instead", DeprecationWarning, stacklevel=2)
    return new_function(x)


print(old_function(21))
