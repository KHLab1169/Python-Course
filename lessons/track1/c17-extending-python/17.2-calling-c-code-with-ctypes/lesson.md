# Calling C code with ctypes

Loading a C library, calling its functions with ctypes, and a look at Cython and C extensions.

## Idea

A great deal of fast, well-tested code is written in C: the operating system's own libraries, maths libraries, compression, image processing. **ctypes**, part of the standard library, lets Python load such a compiled library and call its functions directly, without writing any C or compiling anything yourself.

The steps are always the same. Find and load the library (`ctypes.CDLL(path)`, with `ctypes.util.find_library("m")` to locate the C maths library). Tell ctypes each function's **argument types** and **return type** with `argtypes` and `restype`, because a compiled library carries no type information and C needs exact types. Then call the function like any Python function; ctypes converts Python numbers and bytes into C values and back.

ctypes is great for using existing C libraries. For writing new fast code, **Cython** (Python-like code compiled to C) and full **C extensions** are the next steps; most people never need them, because libraries like NumPy already provide the fast parts. Wrong types in ctypes can crash the whole program rather than raise a tidy exception, so always declare `argtypes` and `restype`.

## How

- `import ctypes, ctypes.util`; `lib = ctypes.CDLL(ctypes.util.find_library("c"))` for the C library (on Windows, `ctypes.cdll.msvcrt`).
- Declare types: `lib.func.argtypes = [ctypes.c_double]`, `lib.func.restype = ctypes.c_double`.
- Common types: `c_int`, `c_long`, `c_double`, `c_char_p` (bytes), `c_size_t`.
- Pass text as bytes: `b"hello"` or `"hello".encode()`.
- Your own C: compile to a shared library (`gcc -shared -fPIC -o libadd.so add.c`) and load it by path.
- Undeclared or wrong types can give garbage or crash; always set `argtypes` and `restype`.

## Common mistakes

**Not declaring `restype`.** ctypes assumes an int, so a function returning a double gives nonsense.

**Passing a str where C expects `char *`.** Encode it to bytes first.

**Expecting Python exceptions from C crashes.** A wrong pointer can end the whole program. Be careful with types and sizes.

**Hard-coding library paths.** They differ between systems. Use `ctypes.util.find_library` and handle Windows separately.

## Key points

- ctypes loads compiled C libraries and calls their functions from Python.
- Always declare `argtypes` and `restype`; C has no type information to discover.
- Text goes to C as bytes; C counts bytes, not characters.
- For writing new fast code, consider Cython or a library like NumPy first.
