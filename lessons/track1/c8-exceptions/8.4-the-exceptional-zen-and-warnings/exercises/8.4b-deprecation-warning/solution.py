import warnings


def new_function(x):
    return x * 2


def old_function(x):
    warnings.warn("old_function is deprecated; use new_function instead",
                  DeprecationWarning, stacklevel=2)
    return new_function(x)


print(old_function(21))      # prints the warning, then 42

# From now on, treat this kind of warning as an error.
warnings.simplefilter("error", DeprecationWarning)
try:
    old_function(21)
except DeprecationWarning as err:
    print("Now it is an error:", err)