# --- add.c ---
/* A tiny C function to call from Python. */
int add(int a, int b) {
    return a + b;
}

# --- build (run in a terminal) ---
# Linux:   gcc -shared -fPIC -o libadd.so add.c
# macOS:   gcc -shared -fPIC -o libadd.dylib add.c
# Windows: cl /LD add.c        (creates add.dll; needs Visual Studio's build tools)

# --- use_add.py ---
import ctypes
import sys
from pathlib import Path

names = {"win32": "add.dll", "darwin": "libadd.dylib"}
library_file = Path(__file__).parent / names.get(sys.platform, "libadd.so")

lib = ctypes.CDLL(str(library_file))   # load our own compiled library
lib.add.argtypes = [ctypes.c_int, ctypes.c_int]
lib.add.restype = ctypes.c_int

print("2 + 3 =", lib.add(2, 3))
print("-10 + 4 =", lib.add(-10, 4))

# Output:
# 2 + 3 = 5
# -10 + 4 = -6
