# Call libc

Use ctypes to call the C library's strlen and abs functions.

## Hints

- Load the C library: ctypes.CDLL(ctypes.util.find_library('c')) on Linux and macOS, ctypes.cdll.msvcrt on Windows.
- Set argtypes and restype for each function so ctypes knows what C expects: strlen takes c_char_p and returns c_size_t; abs takes and returns c_int.
- C strings are bytes, so pass word.encode('utf-8') to strlen.

## Explanation

ctypes turns Python values into C values using the types you declared, calls the C function, and converts the result back. Passing a Python str to a c_char_p argument raises an error, which is the most common first mistake. Declaring types also protects you: a wrong argument raises a Python error instead of crashing the program.
