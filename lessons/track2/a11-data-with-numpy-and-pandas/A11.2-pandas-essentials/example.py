import pandas as pd

df = pd.DataFrame({
    "city": ["Montréal", "Montréal", "Toronto", "Toronto", "Québec"],
    "product": ["pen", "notebook", "pen", "pen", "notebook"],
    "qty": [10, 2, 4, 6, 3],
    "unit_price": [1.25, 4.50, 1.25, 1.10, 4.50],
})
df = df.assign(revenue=df["qty"] * df["unit_price"])  # new column, whole-column math

print(df[df["revenue"] > 5])                          # boolean filter
print(df.groupby("city")["revenue"].sum().sort_values(ascending=False))
print(df.groupby("product").agg(units=("qty", "sum"), avg_price=("unit_price", "mean")))
