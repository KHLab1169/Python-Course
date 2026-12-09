# Examples for 17.2

## Worked example: Calling the C math library

This works on Linux and macOS. ctypes cannot read C header files, so you tell it the argument and return types yourself; without restype it assumes an int and returns nonsense.

## Example 1: Calling functions from the C library

`strlen` counts bytes, not characters, which is why "café" gives 5: that is C's view of a string. Declaring the types lets ctypes convert the Python values correctly. On Windows the same functions come from `msvcrt`.

## Example 2: The maths library and why types matter

With `argtypes` declared, ctypes converts the int 2 to a C double and refuses a string with an ArgumentError instead of passing garbage to C. `hypot` gives the long side of a right-angled triangle (here 5 for sides 3 and 4); Python's `math.hypot` calls this same C function.
