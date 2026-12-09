import ctypes
import ctypes.util
import sys

# The tests use a stand-in for the C library, so this works the same everywhere.
# Load libc, set argtypes and restype for strlen and abs, then call both and print the results.
