# Examples for A8C.2

## Worked example: A round trip that breaks on special characters

The naive codec joined pairs with & and =, so a value containing either character came back split in the wrong place. The standard library's urlencode and parse_qsl escape them, and the same check found no counterexample.

## Example 1: An oracle for a faster function

The fast version used a set to skip repeated work, which quietly dropped duplicates. Comparing it with the slow, obvious version on small random lists exposed that within a few tries.

## Example 2: A metamorphic property for search

There is no way to know exactly which documents a search should return, but adding a document can only add results, never remove them. The buggy search limited itself to the first three matches, so adding a document could push an earlier match out.
