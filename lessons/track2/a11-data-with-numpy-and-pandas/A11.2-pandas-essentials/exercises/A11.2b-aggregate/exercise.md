# Aggregate

Use groupby, merge and pivot_table to answer five business questions.

## Hints

- Write the five questions first, in words. Each one should map to a single groupby, merge or pivot_table.
- Keep facts (sales rows) and attributes (product and customer details) in separate tables, and merge them with validate='many_to_one' so a duplicate key raises instead of multiplying rows.
- pivot_table(index=..., columns=..., values=..., aggfunc='sum', fill_value=0) gives a readable grid. For 'top item per group', sort and use groupby().head(1) or idxmax.

## Explanation

Merging attributes onto the fact table once, then asking every question of that one frame, keeps the answers consistent with each other. validate='many_to_one' turns a silent row explosion (a duplicated product id) into an immediate error, and the assert on len(df) double-checks it. margins=True adds totals, and checking the grand total against a plain sum is a cheap way to catch a filter or join mistake.

## Checklist

- Use groupby, merge and pivot_table to answer five business questions
- Each of the five questions is written in words above the code that answers it
- Merges use validate='many_to_one', so a duplicate key raises
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
