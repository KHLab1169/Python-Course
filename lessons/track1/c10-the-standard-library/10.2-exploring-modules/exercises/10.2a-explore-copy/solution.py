import copy

# The first line of the module's documentation
print(copy.__doc__.splitlines()[0])

# Public names: everything that does not start with an underscore
public = [name for name in dir(copy) if not name.startswith("_")]
print("Public names:", public)

# The names the module itself says are its public interface
print("__all__:", copy.__all__)

# Where the module's source code lives on this computer
print("Source file:", copy.__file__)

# help(copy) would open the full manual page; try it in the interpreter