# Examples for 1.6

## Worked example: Quotes, joining, escapes and raw strings

Single and double quotes do the same job; pick the one that saves you an escape. A backslash starts an escape such as \t (tab), and an r before the quotes makes a raw string where backslashes are just backslashes. The last line shows that é takes two bytes when stored as UTF-8.

## Example 1: Quotes, escapes and raw strings

`\n` and `\t` are single characters: a line break and a tab. The two paths print the same, but the raw string is easier to type and read. Without the `r`, a path like `"C:\new"` would contain a line break where `\n` is.

## Example 2: What print shows and what the interpreter shows

The echo shows the code form with `\t`; print shows the tab itself. "café" has 4 characters but takes 5 bytes in UTF-8, because é needs two bytes. A triple-quoted string keeps its line break.
