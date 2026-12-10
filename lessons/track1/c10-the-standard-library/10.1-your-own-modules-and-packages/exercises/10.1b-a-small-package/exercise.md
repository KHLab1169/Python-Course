# A small package

Make a package called shapes with two modules, circle.py and square.py, and import from it.

## Hints

- A package is a folder that holds modules. Make a folder called shapes next to your main script.
- Put circle.py and square.py inside shapes. An empty file called __init__.py in the folder marks it clearly as a package.
- Import with dots: from shapes import circle, or from shapes.square import area. You can also re-export names in __init__.py so users can write shapes.circle_area.

## Explanation

Python looks for the shapes folder in the same places it looks for modules, starting with the folder of the script you run. Both modules have a function called area, but they never clash because each lives in its own module. A common mistake is running a file from inside the shapes folder, where Python can no longer see the package as a whole.
