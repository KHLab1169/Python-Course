# Examples for 10.2

## Worked example: Asking a module what it contains

dir() lists every name in a module, and __doc__ holds its documentation. help(math.isqrt) shows the same text in a nicer viewer; press q to leave it.

## Example 1: Exploring a module you have not used before

Filtering `dir()` finds every function whose name starts with "m": a quick way to discover `multimode` and the median variants. The first docstring line is usually a one-sentence summary. `__file__` points at the real source file you can open and read.

## Example 2: __all__ controls the star import

The star import brought in only `greet`, the one name in `__all__`. Importing `helper` by name still works: `__all__` describes the public part, it does not lock the rest away. (`exec` here just shows what a star import adds to a fresh namespace.)
