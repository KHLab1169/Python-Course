import ctypes
import ctypes.util
import sys

libc_path = ctypes.util.find_library("c") if sys.platform != "win32" else "msvcrt"
libc = ctypes.CDLL(libc_path)

libc.strlen.argtypes = [ctypes.c_char_p]
libc.strlen.restype = ctypes.c_size_t
libc.abs.argtypes = [ctypes.c_int]
libc.abs.restype = ctypes.c_int

print(libc.strlen(b"Python"))
print(libc.strlen("café".encode("utf-8")), "bytes for", len("café"), "characters")
print(libc.abs(-42))