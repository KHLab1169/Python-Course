from dataclasses import dataclass


class ParseError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


@dataclass(frozen=True)
class Item:
    sku: str
    quantity: int


@dataclass(frozen=True)
class Order:
    customer: str
    items: tuple


def parse_item(raw, path, errors):
    """Parse one item, adding messages prefixed with path to errors; return an Item or None."""
    if not isinstance(raw, dict):
        errors.append(f"{path}: must be an object")
        return None
    before = len(errors)
    sku, quantity = raw.get("sku"), raw.get("quantity")
    if not isinstance(sku, str) or not sku:
        errors.append(f"{path}.sku: must be a non-empty string")
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity < 1:
        errors.append(f"{path}.quantity: must be a whole number of at least 1")
    return Item(sku, quantity) if len(errors) == before else None


def parse_order(raw):
    errors = []
    customer = raw.get("customer") if isinstance(raw, dict) else None
    if not isinstance(customer, str) or not customer:
        errors.append("customer: must be a non-empty string")
    items_raw = raw.get("items") if isinstance(raw, dict) else None
    items = []
    if not isinstance(items_raw, list) or not items_raw:
        errors.append("items: must be a non-empty list")
    else:
        for index, item in enumerate(items_raw):
            items.append(parse_item(item, f"items[{index}]", errors))
            if errors:
                break
    if errors:
        raise ParseError(errors)
    return Order(customer, tuple(items))


if __name__ == "__main__":
    print(parse_order({"customer": "ana", "items": [{"sku": "A", "quantity": 2}]}))
