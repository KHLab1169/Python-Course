# Examples for 4.2

## Worked example: Filling a template from a dictionary

format_map replaces each {name} with the value stored under that key. Inside an f-string, put the key in different quotes from the ones around the string. Width and alignment from chapter 3 work here too.

## Example 1: One template, many records

The template is written once, with widths and decimals, and each record fills it in. Ben's extra "note" key is simply ignored because the template never asks for it.

## Example 2: f-strings and format with a dictionary

Inside the f-string the key uses single quotes because the string itself uses double quotes. The last line asks for a key the dictionary does not have, so it raises a KeyError naming the missing key.
