# Examples for 6.4

## Worked example: Collecting and spreading arguments

In a def line, * and ** collect extra arguments. In a call, they do the opposite and spread a sequence or dictionary out into separate arguments.

## Example 1: Accepting any number of values

`values` is a tuple of however many numbers were passed, and the empty tuple is handled. `tag` takes one required name, any number of text pieces and any number of attributes, which become a dictionary.

## Example 2: Spreading arguments into a call

`*box` passes three separate numbers. `**dims` matches by name, so the order of the dictionary does not matter. `logged` accepts anything and passes it straight on to whichever function it was given: the basic idea behind decorators.
