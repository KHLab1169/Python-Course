# Examples for A15.1

## Worked example: JOIN, GROUP BY and what an index changes

JOIN matches rows from two tables; LEFT JOIN also keeps rows with no match, filling the gaps with NULL, which COALESCE turns into 0. GROUP BY makes one row per group, WHERE filters rows before grouping and HAVING filters groups after. EXPLAIN QUERY PLAN shows the difference an index makes: SCAN reads every row, SEARCH jumps straight to the matching ones.

## Example 1: INNER JOIN drops rows that LEFT JOIN keeps

The inner join reports two authors and silently loses Linus, which is a classic reporting bug: totals look right but people are missing. The LEFT JOIN keeps him with a count of 0, because `COUNT(p.id)` skips NULLs. Filtering for `p.id IS NULL` after a LEFT JOIN is the standard way to ask "who has none?".

## Example 2: A transaction rolls back when something fails

The second order takes one tea and then fails on the mugs. Because both updates ran inside one transaction, the tea update is rolled back too and the stock is exactly as it was. The CHECK constraint is the database enforcing a rule itself, which protects the data even from code that forgets to check.
