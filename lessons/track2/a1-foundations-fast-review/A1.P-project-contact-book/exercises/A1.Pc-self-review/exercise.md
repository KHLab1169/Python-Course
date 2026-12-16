# Self review

Split the code into functions under 20 lines each and give every function a docstring.

Paste your contact book here to check the length of its functions and their docstrings.

## Hints

- Look for functions that do more than one job, usually the menu, and pull each job into a named helper.
- A docstring is a string literal as the first line of a function. One sentence saying what it returns is enough.
- Check yourself: no function longer than 20 lines, no duplicated blocks, and every function testable without typing.

## Explanation

Short, single-purpose functions are easier to name, read and test. Separating logic from input and output is the habit that matters most here, because it is what lets later modules add tests and other interfaces. A useful smell test: if you need 'and' to describe what a function does, split it.

## Checklist

- Split the code into functions under 20 lines each and give every function a docstring
- You could explain each point out loud to someone else
