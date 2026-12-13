# Writes a test file, runs pytest on it and prints the report.
# On your computer, save the test file and run: pytest -q -s
import contextlib, io, re
import pytest
from pathlib import Path

Path("test_orders.py").write_text('''
import pytest

class Shop:
    def __init__(self):
        self.orders = {}
        self.next_id = 1
    def add(self, item, qty):
        order_id, self.next_id = self.next_id, self.next_id + 1
        self.orders[order_id] = (item, qty)
        return order_id

@pytest.fixture(scope="module")
def shop():
    print("\\n  open shop")
    yield Shop()
    print("  close shop")

@pytest.fixture
def make_order(shop):
    made = []
    def make(item="tea", qty=1):
        order_id = shop.add(item, qty)
        made.append(order_id)
        return order_id
    yield make
    for order_id in reversed(made):
        del shop.orders[order_id]
    print(f"  deleted orders {list(reversed(made))}")

def test_two_orders(make_order, shop):
    make_order()
    make_order("cake", 2)
    assert len(shop.orders) == 2

def test_three_orders(make_order, shop):
    for qty in (1, 2, 3):
        make_order(qty=qty)
    assert len(shop.orders) == 3
''')
ARGS = ["-q", "-s", "-p", "no:cacheprovider", "test_orders.py"]

out = io.StringIO()
with contextlib.redirect_stdout(out):
    code = pytest.main(ARGS)
print(re.sub(r" in [\d.]+s", "", out.getvalue()).strip())
print("exit code:", code)
