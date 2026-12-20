# Examples for A7B.3

## Worked example: A factory with a sequence

Each call made a new, valid user with a unique id and email. The second test only cares about the role, so it overrides just that; the typo in the third call was refused instead of quietly making a member.

## Example 1: A builder for an object made in steps

Every with_ method returned the builder, so the calls chained. build() created the real Order at the end, and the two orders built from the same builder don't share a list of items.
