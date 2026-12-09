import io
import pandas as pd

raw = io.StringIO("""order_id,date,city,qty,price
1,2026-11-02,Montréal,3,4.50
2,2026-11-02, Toronto ,two,6.00
3,2026-11-03,Montréal,1,
4,2026-11-04,Québec,2,5.25
5,2026-11-04,toronto,4,6.00
""")
df = pd.read_csv(raw, parse_dates=["date"])
print("numeric columns:", df.select_dtypes("number").columns.tolist())

df["city"] = df["city"].str.strip().str.title()
df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
print("missing values per column:", df.isna().sum()[lambda s: s > 0].to_dict())

clean = df.dropna(subset=["qty", "price"]).copy()
clean["revenue"] = clean["qty"] * clean["price"]
print(clean[["order_id", "city", "qty", "revenue"]].to_string(index=False))
print("rows dropped:", len(df) - len(clean), "| revenue:", clean["revenue"].sum())