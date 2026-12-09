import ctypes
import ctypes.util

libm = ctypes.CDLL(ctypes.util.find_library("m") or ctypes.util.find_library("c"))

libm.pow.argtypes = [ctypes.c_double, ctypes.c_double]
libm.pow.restype = ctypes.c_double
libm.hypot.argtypes = [ctypes.c_double, ctypes.c_double]
libm.hypot.restype = ctypes.c_double

print(libm.pow(2, 10))
print(libm.hypot(3.0, 4.0))

try:
    libm.pow("2", 10)
except ctypes.ArgumentError as error:
    print("ArgumentError:", error)