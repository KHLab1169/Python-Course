import json
from datetime import date
from decimal import Decimal

order = {"id": 7, "placed": date(2026, 11, 20), "total": Decimal("12.50"), "tags": {"gift", "rush"}}

def to_json(value):
    if isinstance(value, (date, Decimal)):
        return str(value)
    if isinstance(value, set):
        return sorted(value)
    raise TypeError(f"cannot serialise {type(value).__name__}")

try:
    json.dumps(order)
except TypeError as error:
    print("TypeError:", error)
text = json.dumps(order, default=to_json, sort_keys=True)
print(text)
back = json.loads(text)
print(type(back["placed"]).__name__, back["tags"])

try:
    json.loads('{"id": 7, "total": 12.5,}')
except json.JSONDecodeError as error:
    print(f"bad JSON at line {error.lineno}, column {error.colno}: {error.msg}")