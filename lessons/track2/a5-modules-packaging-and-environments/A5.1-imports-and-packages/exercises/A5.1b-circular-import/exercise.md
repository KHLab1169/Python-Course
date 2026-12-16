# Circular import

Create a circular import on purpose, read the error and fix it in two different ways.

Keep the three versions in folders called broken, fix1 and fix2. Each has its own modules and a main.py that you run from inside the folder.

## Hints

- Make module A import a name from B at the top, and B import a name from A at the top. Then import A.
- Read the error: cannot import name 'User' from 'models' (Python 3.12 adds 'partially initialized module ... circular import'). models was still running its first line when validators asked for a name defined further down.
- Fix 1: move the shared code to a third module both can import. Fix 2: import the module, not the name (import models) and use models.User inside functions, so the lookup happens later.

## Explanation

from X import name needs name to exist right now, but in a cycle the other module has only run its first lines. Fix 1 removes the cycle and is usually the better design: shared helpers belong below both modules. Fix 2 works because import models only needs the module object, and models.User is looked up later. When the import is needed only for type hints, put it under if TYPE_CHECKING: instead.

## Checklist

- Create a circular import on purpose, read the error and fix it in two different ways
- The error message is copied and explained: which module was still half loaded
- Two different fixes, such as moving the shared code to a third module and importing inside the function
- It runs from a fresh start without errors
