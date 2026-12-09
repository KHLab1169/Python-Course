# Examples for A3.4

## Worked example: Groups, named groups and lazy matching

Always write patterns as raw strings (r'...') so backslashes reach the regex engine intact. re.VERBOSE lets you spread a pattern over lines and comment it.

## Example 1: Named groups, finditer and sub with a function

`fullmatch` rejects the garbage line, and `groupdict` gives named parts. `finditer` reports where each match is. `re.sub` accepts a function, so each match can be converted with real code, or a template with group references like `\3`.

## Example 2: Greedy versus lazy, and a verbose pattern

The greedy `.*` ran from the first `<b>` to the last `</b>`, swallowing " and "; the lazy `.*?` stopped at each closing tag. The verbose pattern explains each piece in comments and accepts several phone formats while rejecting a malformed one.
