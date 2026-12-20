def item_errors(raw, path):
    errors = []
    if not isinstance(raw.get("sku"), str):
        errors.append(f"{path}.sku: must be text")
    if not isinstance(raw.get("quantity"), int) or raw["quantity"] < 1:
        errors.append(f"{path}.quantity: must be a whole number of at least 1")
    return errors


order = {"items": [{"sku": "A", "quantity": 2}, {"sku": 7, "quantity": 1}, {"sku": "C", "quantity": 0}]}
problems = [e for i, item in enumerate(order["items"]) for e in item_errors(item, f"items[{i}]")]
print("\n".join(problems))
