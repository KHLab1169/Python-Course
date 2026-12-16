# Queries

Write joins, GROUP BY with HAVING and a parametrized search. Show an injection attempt failing.

Write the safe search as `search_books(term)`, which returns the list of matching titles.

## Hints

- Load the schema with executescript, insert a few authors, books and orders with executemany, then write each query and print its rows.
- Revenue per author is a chain of joins: authors to books to order_items. GROUP BY the author, SUM(quantity * unit_price_cents), and filter groups with HAVING, which runs after grouping (WHERE runs before).
- For search, build the LIKE pattern in Python ('%' + term + '%') and pass it as a parameter. To see why that matters, also build the same query with an f-string and feed both the input ' OR 1=1 --.

## Explanation

HAVING filters groups after aggregation, which is why it can use revenue_cents while WHERE cannot. The parametrized search treats the attack string as text to look for, so it finds nothing; the f-string version lets the input close the quote and append OR 1=1, so it returns every row. LIKE in SQLite is case-insensitive for ASCII, which is why 'earth' matches 'Earthsea'.

## Checklist

- Write joins, GROUP BY with HAVING and a parametrized search
- Revenue per author uses joins, GROUP BY and a HAVING filter on the total
- The search uses a ? placeholder, and the injection string finds nothing and changes nothing
- Show an injection attempt failing
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
