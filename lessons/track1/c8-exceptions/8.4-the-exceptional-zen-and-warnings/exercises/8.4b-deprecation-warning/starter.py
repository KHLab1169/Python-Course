import warnings

def new_function(x):
    return x * 2

def old_function(x):
    pass  # warn with DeprecationWarning, then call new_function

# Then turn DeprecationWarning into an error and show it
