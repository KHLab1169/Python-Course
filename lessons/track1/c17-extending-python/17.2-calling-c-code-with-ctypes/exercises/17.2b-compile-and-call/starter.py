# --- add.c ---
/* Write int add(int a, int b) here. */

# --- use_add.py ---
import ctypes
import sys
from pathlib import Path

# Compile add.c in a terminal first (gcc -shared -fPIC -o libadd.so add.c on Linux).
# The tests use a stand-in for your compiled library, so the last part runs here too.
