# Examples for 18.2

## Worked example: Building a wheel

python -m build creates two files in dist/: a wheel (.whl), which installs quickly, and a source archive (.tar.gz). Either one can be copied to another computer and installed with pip install. py3-none-any in the wheel's name means it works with any Python 3 on any system, because it contains only Python code.

## Example 1: Building and installing a wheel

`py3-none-any` in the wheel name means "any Python 3, no compiled code, any operating system". Installing it into a brand new environment proves the package works outside your project folder, which catches files you forgot to include.

## Example 2: What a wheel contains

A wheel is just a ZIP archive: the package files plus a `dist-info` folder with metadata and the entry points pip uses to create commands. The file name itself encodes the name, version and which Pythons and systems it supports. Real wheels are made by `python -m build`; this one was assembled by hand only to look inside.
