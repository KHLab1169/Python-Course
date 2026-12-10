$ cat orders.py
from typing import TypedDict

class Order(TypedDict):
    item: str
    qty: int

def total_qty(orders: list[Order]) -> int:
    return sum(o["qty"] for o in orders)

def find(orders: list[Order], item: str) -> Order | None:
    for o in orders:
        if o["item"] == item:
            return o
    return None

def describe(orders: list[Order]) -> str:
    tea = find(orders, "tea")
    return f"{tea['qty']} teas"           # line 22

def parse_qty(text):                      # line 25: no annotations
    return int(text)

orders: list[Order] = [{"item": "tea", "qty": "2"}]
print(total_qty(orders) + "3")
$ mypy orders.py
orders.py:22: error: Value of type "Order | None" is not indexable  [index]
orders.py:29: error: Incompatible types (expression has type "str", TypedDict item "qty" has type "int")  [typeddict-item]
orders.py:30: error: Unsupported operand types for + ("int" and "str")  [operator]
Found 3 errors in 1 file (checked 1 source file)
$ mypy --strict orders.py
orders.py:22: error: Value of type "Order | None" is not indexable  [index]
orders.py:25: error: Function is missing a type annotation  [no-untyped-def]
...
Found 4 errors in 1 file (checked 1 source file)