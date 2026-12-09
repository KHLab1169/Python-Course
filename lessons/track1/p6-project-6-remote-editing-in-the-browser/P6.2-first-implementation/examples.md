# Examples for P6.2

## Worked example: Seeing where a path really points

resolve() works out the .. parts, so you can see the real destination before touching any file. On Windows you will see WindowsPath and backslashes instead of PosixPath.

## Example 1: The whole first editor, tested without a browser

Saving answered with 302, a redirect back to the edit page, and the file really changed. The attempt to escape the folder was refused with 403 before anything was read. Both pages use the same `safe_path` check, so it cannot be forgotten in one of them.

## Example 2: Where does a path really point?

`..` climbs out of the folder, and joining an absolute path replaces the base completely. Only after `resolve()` can you see where a path truly leads, which is why the check uses the resolved path.
