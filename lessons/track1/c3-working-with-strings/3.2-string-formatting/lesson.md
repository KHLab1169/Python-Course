# String formatting

Building strings from values with f-strings and str.format, with a short look at the older % style you will see in old code.

## Idea

Programs constantly turn values into text: "Ada scored 87.5 points", "Total: $12.40". Gluing pieces together with `+` and `str()` works but gets messy fast. **String formatting** lets you write the sentence once as a template with gaps, and have Python fill the gaps with values.

The modern way is the **f-string**: put an `f` before the opening quote and write any expression inside curly brackets. `f"{name} scored {score}"` replaces `{name}` and `{score}` with their values. Because the expressions sit right where they appear in the sentence, f-strings are the easiest to read, and they are what you should use in new code.

Two older styles are still common. `"{} scored {}".format(name, score)` fills the gaps from arguments; it is useful when the template comes from somewhere else, such as a settings file. The `%` style, `"%s scored %d" % (name, score)`, comes from C and appears in old code and in the `logging` module. You only need to recognise it.

## How

- f-strings: `f"text {expression} text"`. Anything that gives a value can go in the brackets: `{price * 2}`, `{name.upper()}`.
- A colon inside the brackets adds a format spec: `{score:.1f}` shows one decimal place (more in 3.3).
- `{value!r}` shows the repr, quotes included: handy when debugging.
- `{value=}` (Python 3.8+) shows both the expression and its value: `f"{total=}"` gives `total=12`.
- `str.format`: `"{} and {}".format(a, b)`, `"{0} {1} {0}".format(a, b)`, `"{name}".format(name=a)`.
- To show a real curly bracket, double it: `f"{{not a gap}}"`.

## Common mistakes

**Forgetting the `f`.** `"{name} scored"` prints the brackets literally. The `f` must come right before the quote.

**Mixing quote types inside an f-string.** `f"{data["key"]}"` fails before Python 3.12. Use the other quote inside: `f"{data['key']}"`.

**Formatting a string as a number.** `f"{'12':.2f}"` raises a ValueError. Convert first: `f"{float(text):.2f}"`.

**Using `+` with numbers.** `"Total: " + 12` raises a TypeError; an f-string handles the conversion for you.

## Key points

- f-strings (`f"...{value}..."`) are the clearest way to build text from values.
- A colon adds formatting: `{x:.2f}` for two decimals.
- `str.format` fills a template later; the `%` style is for reading old code.
- Double the brackets to show a literal `{` or `}`.
