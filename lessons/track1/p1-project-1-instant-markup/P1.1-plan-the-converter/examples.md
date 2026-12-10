# Examples for P1.1

## Worked example: Escaping text and splitting it into lines

html.escape turns characters that mean something in HTML (&, < and >) into safe codes, so your text always shows as text. splitlines gives you the lines, including the empty ones that separate paragraphs.

## Example 1: A generator that yields blocks of text

Lines are collected until a blank line ends the block; several blank lines in a row produce no empty blocks, and the last block is yielded after the loop. The list items came out as one block, which the next step will treat specially.

## Example 2: Escaping and inline emphasis

Escaping happens first, so the `&` and `<` from the text cannot be confused with real HTML. `.+?` stops at the first closing star; the greedy `.+` in the last line runs to the last star and swallows "and" into one emphasis.
