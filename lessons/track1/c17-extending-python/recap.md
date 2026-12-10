# Recap: Extending Python

## Summary

- Write the whole program in Python first; only a small hot spot ever needs faster code.
- Measure with time.perf_counter, timeit and cProfile before deciding anything.
- A better data structure or algorithm often fixes the speed problem without C.
- ctypes calls functions in existing C libraries; you declare their argument and return types.
- You can compile your own C into a shared library and load it with ctypes.
- Cython and the C API are the next step for larger extensions.

## Functions

| Call | What it does |
| --- | --- |
| time.perf_counter() | A precise clock for measuring how long code takes. |
| cProfile.run(code, filename) | Profiles code and saves the results. |
| pstats.Stats(filename) | Loads, sorts and prints a saved profile. |
| dict.fromkeys(items) | Builds a dict from items; a fast way to remove duplicates in order. |
| ctypes.CDLL(path) | Loads a C shared library. |
| ctypes.util.find_library(name) | Finds a system library such as 'c' or 'm'. |
| ctypes.cdll.msvcrt | The C runtime library on Windows. |
| func.argtypes / func.restype | Declare a C function's argument and return types. |
| ctypes.c_int, c_double, c_char_p, c_size_t | C data types for ctypes declarations. |
| gcc -shared -fPIC -o libname.so file.c | Compiles C code into a shared library. |

## Next

Chapter 18 turns your programs into packages that other people can install with pip.
