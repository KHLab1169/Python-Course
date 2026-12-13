# Call two functions from the C standard library.
import ctypes
import ctypes.util
import sys

if sys.platform == "win32":
    libc = ctypes.cdll.msvcrt                           # the C library on Windows
else:
    libc = ctypes.CDLL(ctypes.util.find_library("c"))   # libc on Linux and macOS

# Describe the C functions: size_t strlen(const char *s) and int abs(int n)

word = "teapot"
print("strlen:", libc.strlen(word.encode("utf-8")))     # C strings are bytes, so encode first
print("abs:", libc.abs(-42))

# Output:
# strlen: 6
# abs: 42
