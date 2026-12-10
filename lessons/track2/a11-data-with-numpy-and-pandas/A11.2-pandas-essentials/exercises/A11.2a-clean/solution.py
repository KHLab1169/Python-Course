"""Clean a messy orders CSV and print a log of every decision.  Run: python clean.py"""
import io

import pandas as pd

RAW = """Order ID, Order Date ,Customer,City,Product,Qty,Unit Price
1001,2026-01-05,Ana Silva,Montréal,Notebook,2,$4.50
1002,05/01/2026,Ben Roy,montreal ,Pen,10,$1.25
1003,2026-01-07,Chloé Martin,Québec,Notebook,,$4.50
1004,2026-01-07,Dev Patel,Toronto,Backpack,1,"$1,049.00"
1004,2026-01-07,Dev Patel,Toronto,Backpack,1,"$1,049.00"
1005,2026-01-09,Ana Silva,MONTREAL,Pen,5,N/A
1006,2026/01/10,Eve Tremblay,Quebec,stapler,1,$12.99
1007,,Frank Li,Toronto,Notebook,3,$4.50
1008,2026-01-12,Gita Rao,Ottawa,Pen,-2,$1.25
"""

log: list[str] = []
df = pd.read_csv(io.StringIO(RAW), na_values=["N/A", ""])
log.append(f"loaded {len(df)} rows, columns {list(df.columns)}")

# 1. Column names: strip spaces, snake_case
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# 2. Exact duplicate rows are double exports, not two sales
dupes = int(df.duplicated().sum())
df = df.drop_duplicates()
log.append(f"dropped {dupes} exact duplicate row(s)")

# 3. Text: trim, then map spelling variants to one canonical name
df["city"] = df["city"].str.strip().str.casefold().replace(
    {"montreal": "montréal", "quebec": "québec"}).str.title()
df["product"] = df["product"].str.strip().str.title()
log.append(f"cities after normalising: {sorted(df['city'].unique())}")

# 4. Money: remove $ and thousands separators, then convert
df["unit_price"] = pd.to_numeric(df["unit_price"].str.replace(r"[$,]", "", regex=True))

# 5. Dates: parse each known format separately. One 'mixed' guess would read
#    05/01/2026 and 2026-01-05 inconsistently. Slash dates are day-first in this export.
iso = pd.to_datetime(df["order_date"], format="%Y-%m-%d", errors="coerce")
dmy = pd.to_datetime(df["order_date"], format="%d/%m/%Y", errors="coerce")
ymd = pd.to_datetime(df["order_date"], format="%Y/%m/%d", errors="coerce")
df["order_date"] = iso.fillna(dmy).fillna(ymd)
log.append(f"{int(df['order_date'].isna().sum())} order(s) with no date kept; excluded from time-based analysis")

# 6. Missing price: fill with that product's median price from other rows
missing_price = df["unit_price"].isna()
df["unit_price"] = df["unit_price"].fillna(df.groupby("product")["unit_price"].transform("median"))
log.append(f"filled {int(missing_price.sum())} missing price(s) with the product's median price")

# 7. Quantity: missing cannot be guessed; negative means a return, which is out of scope here
bad_qty = df["qty"].isna() | (df["qty"] <= 0)
log.append(f"dropped {int(bad_qty.sum())} row(s) with missing or non-positive qty: "
           f"orders {df.loc[bad_qty, 'order_id'].tolist()}")
df = df[~bad_qty].astype({"qty": "int64"})

df = df.assign(revenue=df["qty"] * df["unit_price"]).reset_index(drop=True)

print("\n".join("- " + line for line in log))
print(df.dtypes.to_string())
print(df.to_string())

assert df["order_id"].is_unique
assert df.loc[df["order_id"] == 1002, "order_date"].item() == pd.Timestamp("2026-01-05")
assert set(df["city"]) == {"Montréal", "Québec", "Toronto"}
