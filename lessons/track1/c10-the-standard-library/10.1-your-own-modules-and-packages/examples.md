# Examples for 10.1

## Worked example: A module you write yourself

Save both files in the same folder and run main.py. The test line in temperature.py does not print, because when a file is imported its __name__ is the module name, not "__main__".

## Example 1: Making and importing a module

The example writes a module file and imports it, as you would with a file saved next to your program. The load message appears once even though the module is imported twice, and the test block does not run, because `__name__` is "temperature" rather than "__main__".

## Example 2: A small package with __init__.py

The folder `shapes` with an `__init__.py` is a package. `import shapes.square` reaches one module inside it. `__init__.py` runs when the package is first imported and can re-export handy names, which is why `circle_area` is available straight from `shapes`.
