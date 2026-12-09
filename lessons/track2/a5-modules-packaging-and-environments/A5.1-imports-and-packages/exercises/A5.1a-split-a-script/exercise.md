# Split a script

Turn a 300-line script into a package of three modules whose __init__.py exposes a clean API.

## Hints

- Group the script's functions by job: reading input, computing results, presenting output. Those are your three modules.
- Inside the package, import siblings with relative imports such as from .loader import read_words.
- In __init__.py, import the few names users need and list them in __all__. Callers then write from textstats import analyze_file.

## Explanation

Each module has one responsibility and no module imports the package's __init__, which avoids cycles. The __init__ file is the public face: callers depend on analyze_file, not on where it lives, so you can move code between modules later. A common mistake is using absolute imports like from loader import ..., which only works when you happen to run from inside the package folder.

## Checklist

- Turn a 300-line script into a package of three modules whose __init__.py exposes a clean API
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
