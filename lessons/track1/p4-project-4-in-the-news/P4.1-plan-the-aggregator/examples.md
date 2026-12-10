# Examples for P4.1

## Worked example: Reading the dates that feeds use

RSS feeds write dates the way email does. parsedate_to_datetime turns that text into a real datetime, which you can format and compare so stories can be sorted newest first.

## Example 1: Reading an RSS document

`findtext` reads the text of a child by path, and `findall` returns every item. The date string becomes a real `datetime`, which can be formatted, compared and sorted.

## Example 2: One item type for every source

A `dataclass` writes `__init__` and `__repr__` for you, giving every headline the same shape whatever feed or API it came from. With one item type, sorting all sources into a single timeline is one line.
