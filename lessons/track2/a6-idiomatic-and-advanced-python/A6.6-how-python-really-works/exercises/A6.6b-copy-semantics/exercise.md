# Copy semantics

Find and fix an aliasing bug involving nested lists. Say whether you used copy or deepcopy and why.

## Hints

- Start from a template structure such as a board of lists, and make 'fresh' copies of it for each game.
- Use .copy() and change an inner list. Does the template change too?
- A shallow copy duplicates only the outer list. copy.deepcopy duplicates every level.

## Explanation

TEMPLATE.copy() makes a new outer list, but its items are the same three row objects, so writing to game1[0] writes to the template. deepcopy is the right fix here because the structure is nested. For exactly one level of nesting, copying each row with row[:] is cheaper and just as correct.
