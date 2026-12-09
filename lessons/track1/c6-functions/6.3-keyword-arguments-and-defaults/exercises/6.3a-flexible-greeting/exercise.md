# Flexible greeting

Write hello(name, greeting='Hello', punctuation='!') and call it four different ways.

## Hints

- Give greeting and punctuation default values in the def line.
- Return f'{greeting}, {name}{punctuation}'.
- Call it with only a name, with a name and a greeting, with punctuation named, and with every argument named in a different order.

## Explanation

Naming an argument lets you skip the ones before it and keeps calls readable. Parameters with defaults must come after those without in the def line, or Python reports a SyntaxError.
