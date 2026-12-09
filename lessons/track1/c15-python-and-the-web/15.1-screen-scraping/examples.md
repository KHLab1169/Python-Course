# Examples for 15.1

## Worked example: Printing the headings of a page

You never search the text yourself. The parser walks through the page and calls your methods as it meets tags and text; your class only remembers where it is.

## Example 1: Collecting links with html.parser

The parser remembers the `href` when an `<a>` opens and pairs it with the link's text. The `<a name="top">` has no href, so it is skipped. `dict(attrs)` turns the attribute pairs into a dictionary that is easy to read.

## Example 2: The same kind of job with Beautiful Soup

`select` uses CSS selectors, the same ones used to style pages, so "rows of the table with class prices" is one short string. Beautiful Soup builds a tree, which makes nested data like tables much easier than tracking flags by hand.
