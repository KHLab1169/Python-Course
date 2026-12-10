# Practice: Examples that test themselves

Write slugify(title), which turns a title into the lower-case, hyphenated form used in web addresses, and document it with doctest examples that run.

Specification:
- Lower-case the title, turn every run of characters that are not letters or digits into a single hyphen, and remove hyphens at the start and end.
- Letters and digits means str.isalnum() is True, so accented letters stay.
- The docstring must contain at least three >>> examples, including one with an empty or punctuation-only title, and all of them must pass when run with doctest.

Examples:
- slugify("Hello, World!") returns "hello-world"
- slugify("  Python 3.14 is out  ") returns "python-3-14-is-out"
- slugify("Café crème") returns "café-crème"
- slugify("!!!") returns ""

## Hints

- Build the words yourself: walk the lower-cased title, add letters and digits to the current word, and when you meet anything else, finish the current word if there is one.
- Join the words with "-". Empty words never get added, so there are no double or edge hyphens.
- A doctest example is a line starting with >>> followed by the exact repr of the result on the next line, for example 'hello-world' with quotes.

## Explanation

Doctests make the documentation honest: the examples a reader sees are run, so they cannot silently go out of date. They suit small pure functions like this one; larger behaviour belongs in unittest or pytest. Writing the examples first, as the lesson suggests, is test-driven development in its lightest form. It works the other way too: a doctest that documents the wrong output, such as 'tea time' for slugify("Tea time"), fails, which is exactly what you want.
