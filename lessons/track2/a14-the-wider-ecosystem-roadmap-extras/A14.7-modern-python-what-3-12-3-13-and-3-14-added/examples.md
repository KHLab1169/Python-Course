# Examples for A14.7

## Worked example: f-strings versus t-strings

The f-string has already glued the dangerous value into the markup, so nothing downstream can tell them apart. The t-string keeps the text parts and the values separate, so a function such as html() or sql() can escape or parameterise the values and leave the template text alone. That separation is the whole point of PEP 750.

## Example 1: Small 3.12 to 3.14 conveniences in one place

Each line replaces an older, wordier pattern: `dataclasses.replace` or a manual copy, `TypeVar("T")` declarations, a slicing loop for chunks, and `except (ValueError, TypeError):`. None of them is required, but they make intent clearer, and recognising them helps when you read newer code.

## Example 2: Lazy annotations and annotationlib

Annotations are now computed only when something asks for them, so a class can refer to another defined later without writing `"Person"` in quotes, and importing a module no longer pays for evaluating every hint. Tools choose a format: VALUE evaluates the hints, STRING gives the source text, and FORWARDREF fills in placeholders for names that do not exist yet instead of raising NameError.
