# Examples for A11.2

## Worked example: Filter, add a column, group

Each step returns a new DataFrame or Series instead of changing the old one. Named aggregation, agg(new_name=(column, function)), gives readable column names in one step.

## Example 1: Cleaning messy columns and handling missing values

Only `order_id` and `price` were read as numbers: `qty` was read as text because of the value "two", so it was coerced to numbers, turning "two" into NaN. Messy city names were normalised. The rows with missing quantity or price were dropped explicitly and counted, rather than quietly producing a wrong total.

## Example 2: groupby, merge and pivot_table

`groupby` with named aggregations counted orders and summed revenue per store; `merge` added each store's city and manager, and `validate` would raise if a store appeared twice in the lookup table. The pivot table cross-tabulates revenue by store and product, with 0 where a store sold none.
