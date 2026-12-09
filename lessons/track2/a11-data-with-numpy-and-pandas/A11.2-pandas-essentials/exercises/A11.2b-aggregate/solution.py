"""Five business questions answered with groupby, merge and pivot_table.  Run: python aggregate.py"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(7)
products = pd.DataFrame({
    "product_id": [1, 2, 3, 4, 5],
    "product": ["Pen", "Notebook", "Backpack", "Stapler", "Lamp"],
    "category": ["Supplies", "Supplies", "Bags", "Supplies", "Furniture"],
    "price": [1.25, 4.50, 49.00, 12.99, 34.00],
})
customers = pd.DataFrame({
    "customer_id": range(1, 41),
    "segment": rng.choice(["Student", "Business", "Home"], 40, p=[0.5, 0.3, 0.2]),
    "region": rng.choice(["QC", "ON", "BC"], 40, p=[0.5, 0.35, 0.15]),
})
n = 600
sales = pd.DataFrame({
    "order_id": np.arange(1, n + 1),
    "date": pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 181, n), unit="D"),
    "customer_id": rng.integers(1, 41, n),
    "product_id": rng.choice(products["product_id"], n, p=[0.35, 0.3, 0.1, 0.15, 0.1]),
    "qty": rng.integers(1, 6, n),
})

df = (sales
      .merge(products, on="product_id", how="left", validate="many_to_one")
      .merge(customers, on="customer_id", how="left", validate="many_to_one"))
assert len(df) == len(sales)
df["revenue"] = df["qty"] * df["price"]
df["month"] = df["date"].dt.to_period("M")

print("Q1. Which region brings in the most revenue?")
q1 = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
print(q1.round(2).to_string(), "\n")

print("Q2. What is the best-selling product (by units) in each region?")
units = df.groupby(["region", "product"])["qty"].sum().reset_index()
q2 = units.sort_values(["region", "qty"], ascending=[True, False]).groupby("region").head(1)
print(q2.to_string(index=False), "\n")

print("Q3. How does monthly revenue move, by category?")
q3 = df.pivot_table(index="month", columns="category", values="revenue",
                    aggfunc="sum", fill_value=0, margins=True, margins_name="Total")
print(q3.round(0).to_string(), "\n")

print("Q4. Which customer segment spends most per order?")
q4 = df.groupby("segment").agg(orders=("order_id", "count"), avg_order=("revenue", "mean"),
                               total=("revenue", "sum")).sort_values("avg_order", ascending=False)
print(q4.round(2).to_string(), "\n")

print("Q5. What share of revenue comes from the top 3 products?")
by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
share = by_product.head(3).sum() / by_product.sum()
print(f"{', '.join(by_product.head(3).index)}: {share:.0%} of revenue")

assert abs(q3.loc["Total", "Total"] - df["revenue"].sum()) < 1e-6
