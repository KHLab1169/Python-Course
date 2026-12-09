import contextlib, io, json, re
import pytest
from pathlib import Path

Path("pricing.py").write_text('''def total(prices, discount=0):
    if discount < 0 or discount > 1:
        raise ValueError("discount must be between 0 and 1")
    subtotal = sum(prices)
    if subtotal > 100:
        subtotal -= 5
    return round(subtotal * (1 - discount), 2)
''')
Path("test_pricing.py").write_text('''from pricing import total
def test_simple():
    assert total([10, 20]) == 30
def test_discount():
    assert total([50], discount=0.1) == 45.0
def test_wrong_expectation():
    assert total([60, 60]) == 120
''')

def summarise():
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        pytest.main(["-q", "-p", "no:cacheprovider", "test_pricing.py", "--tb=no", "-rf"])
    text = out.getvalue()
    failures = re.findall(r"^FAILED (\S+) - (.*)$", text, re.M)
    counts = dict((k, int(v)) for v, k in re.findall(r"(\d+) (passed|failed)", text))
    import trace
    tracer = trace.Trace(count=True, trace=False)
    import importlib, pricing
    importlib.reload(pricing)
    for args in ([10, 20],), ([50],), ([60, 60],):
        tracer.runfunc(pricing.total, *args)
    tracer.runfunc(pricing.total, [50], discount=0.1)
    ran = {line for (f, line) in tracer.results().counts if f.endswith("pricing.py")}
    missing = [n for n in range(2, 8) if n not in ran]
    return {"counts": counts, "failures": [f"{loc} {msg[:60]}" for loc, msg in failures], "missing_lines": missing}

print(json.dumps(summarise(), indent=1))