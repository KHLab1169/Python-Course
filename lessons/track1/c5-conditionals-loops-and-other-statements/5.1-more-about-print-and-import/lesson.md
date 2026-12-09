# More about print and import

print with several values, sep and end, and importing with as.

## Idea

`print` does more than show one value. Give it several values separated by commas and it writes them with a space between, converting numbers to text for you. Two optional settings change how it writes: `sep` is what goes **between** the values (a space by default) and `end` is what goes **after** the last one (a newline by default).

Changing `end` lets several `print` calls build up a single line, which is useful for progress messages and for printing items of a loop side by side. Changing `sep` builds things like dates, paths and CSV lines without joining strings by hand.

`import` has its own small options. `import math as m` gives the module a shorter name; long module names are often shortened by convention (`import numpy as np`). `from math import ceil as round_up` imports one name under a name you choose, which helps when two modules use the same name or when a clearer name reads better in your code.

## How

- `print(a, b, c)` writes the values separated by spaces and ends with a newline.
- `sep="..."` sets the separator; `sep=""` puts values right next to each other.
- `end="..."` sets what comes after; `end=""` keeps the next print on the same line.
- `print()` with nothing prints an empty line.
- `import module as short` renames a module; `from module import name as other` renames one name.
- `print(..., file=f)` writes to an open file instead of the screen (chapter 11).

## Common mistakes

**Putting `sep` or `end` before the values.** They must come last and be named: `print(a, b, sep="-")`.

**Forgetting the final newline after `end=""`.** The next output then starts on the same line. Finish with `print()`.

**Renaming to a confusing name.** `import math as m` is fine; `import math as random` invites mistakes. Pick names that say what the thing is.

## Key points

- `print` takes several values; `sep` goes between them and `end` after them.
- `end=""` keeps the cursor on the same line; `print()` alone ends a line.
- `import x as y` and `from x import a as b` choose the name used in your file.
