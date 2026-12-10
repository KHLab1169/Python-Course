# Examples for 16.1

## Worked example: Examples that test themselves

Each >>> line is run, and its result is compared with the line under it. The examples are documentation and tests at the same time: if someone changes the function and breaks it, doctest says so.

## Example 1: Examples that test themselves

`testmod` found the three examples in the docstring and all passed, which is what `failed=0` reports. Choosing the examples first settled two questions in advance: extra spaces are ignored and an empty name gives an empty string.

## Example 2: What a failing doctest looks like

Both examples fail, and for each one doctest shows the call, what was expected and what the code returned. The bug is `//`, which gives whole numbers, where `/` was needed. Notice that even `4` versus `4.0` counts as a failure: doctest compares the printed text exactly. (A real report also names the file and line.)
