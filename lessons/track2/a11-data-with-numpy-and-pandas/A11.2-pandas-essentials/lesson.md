# pandas essentials

Series and DataFrames, indexing, dtypes, missing data, groupby, merge and pivot tables.

## Idea

**pandas** is the standard tool for tabular data. A **DataFrame** is a table with labelled columns (each a **Series** with its own dtype) and an **index** labelling the rows. You load data with `pd.read_csv`, inspect it with `head()`, `info()` and `describe()`, and select with `df["col"]`, `df[["a", "b"]]`, `df.loc[row_labels, cols]` (by label) and `df.iloc[positions]` (by position). Filters use boolean masks just like NumPy: `df[(df.city == "Montréal") & (df.qty > 2)]`.

Real data is messy, so cleaning comes first. Check `dtypes` (numbers read as text are common), convert with `pd.to_numeric(..., errors="coerce")` and `pd.to_datetime`, and handle **missing data** (`NaN`) deliberately with `isna()`, `dropna()` or `fillna()`; never let it silently skew a mean.

Analysis is mostly three operations. **groupby** splits rows into groups, applies aggregations and combines the results: `df.groupby("city")["revenue"].sum()`, or `.agg(total=("revenue", "sum"), orders=("id", "count"))`. **merge** joins two tables on key columns, like SQL joins (`how="left"` keeps every row of the left table). **pivot_table** reshapes into a cross-tab with one variable down the side and another across the top.

## How

- `pd.read_csv(path, parse_dates=["date"])`; `df.info()`, `df.describe()`, `df.head()`.
- Select: `df["c"]`, `df.loc[mask, ["a", "b"]]`, `df.iloc[0:5]`; new columns: `df["total"] = df.qty * df.price`.
- Clean: `pd.to_numeric(s, errors="coerce")`, `df.isna().sum()`, `fillna`, `dropna`, `str.strip()`.
- `df.groupby(keys).agg(name=(column, func))`; `.reset_index()` to get columns back.
- `pd.merge(left, right, on="key", how="left", validate="many_to_one")`.
- `df.pivot_table(index=..., columns=..., values=..., aggfunc="sum", fill_value=0)`.

## Common mistakes

**Analysing before checking dtypes.** Numbers stored as text sort and add wrongly. Inspect `dtypes` first.

**Ignoring NaN.** Means and counts silently change. Decide how to handle missing values and count what you drop.

**Merges that duplicate rows.** Duplicate keys multiply rows. Use `validate=` to catch it.

## Key points

- DataFrames are labelled tables; select with columns, masks, `loc` and `iloc`.
- Clean first: fix dtypes, normalise text, handle missing values deliberately.
- groupby/agg summarises, merge joins tables, pivot_table cross-tabulates.
- Validate merges and count dropped rows.
