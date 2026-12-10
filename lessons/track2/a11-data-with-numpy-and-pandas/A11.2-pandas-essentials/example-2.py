import pandas as pd

orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5, 6],
    "store": ["MTL", "TOR", "MTL", "QC", "TOR", "MTL"],
    "product": ["tea", "tea", "cake", "tea", "cake", "cake"],
    "revenue": [13.5, 24.0, 9.0, 10.5, 18.0, 4.5],
})
stores = pd.DataFrame({"store": ["MTL", "TOR", "QC"], "city": ["Montréal", "Toronto", "Québec"], "manager": ["Ada", "Ben", "Cy"]})

summary = orders.groupby("store").agg(orders=("order_id", "count"), revenue=("revenue", "sum")).reset_index()
report = summary.merge(stores, on="store", how="left", validate="one_to_one").sort_values("revenue", ascending=False)
print(report[["city", "manager", "orders", "revenue"]].to_string(index=False))
print()
print(orders.pivot_table(index="store", columns="product", values="revenue", aggfunc="sum", fill_value=0))