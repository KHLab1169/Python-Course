# Compile and call

Write a tiny C function that adds two integers, compile it as a shared library, and call it from Python with ctypes.

## Hints

- Write add.c with one function: int add(int a, int b) { return a + b; }
- Compile it as a shared library: on Linux gcc -shared -fPIC -o libadd.so add.c (on macOS name it libadd.dylib).
- In Python, load it with ctypes.CDLL and the full path to the file, set argtypes and restype, and call lib.add(2, 3).

## Explanation

-shared makes a library other programs can load instead of a standalone program, and -fPIC lets it be loaded at any memory address. Loading by full path avoids 'cannot open shared object file' errors, which happen when the library is not in a folder the system searches. For bigger jobs, Cython lets you write Python-like code that compiles to C without writing C at all.
