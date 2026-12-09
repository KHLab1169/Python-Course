# --- testpilot/samples.py ---
"""A sample module with branches, and two test files of different quality, used in demos and tests."""

PRICING = """def price_with_discount(price, quantity, member=False):
    if price < 0 or quantity < 0:
        raise ValueError('price and quantity must not be negative')
    total = price * quantity
    if quantity >= 10:
        total *= 0.9
    if member:
        total -= 5
    return round(max(total, 0), 2)


def shipping(total, express=False):
    if total >= 100:
        return 0.0 if not express else 10.0
    return 15.0 if express else 5.0
"""

PRICING_TESTS_PARTIAL = """from pricing import price_with_discount


def test_simple_price():
    assert price_with_discount(10, 2) == 20
"""

PRICING_TESTS_FULL = """import pytest
from pricing import price_with_discount, shipping


def test_simple_price():
    assert price_with_discount(10, 2) == 20


def test_bulk_discount_starts_at_ten():
    assert price_with_discount(10, 9) == 90
    assert price_with_discount(10, 10) == 90


def test_member_discount_never_negative():
    assert price_with_discount(10, 1, member=True) == 5
    assert price_with_discount(2, 1, member=True) == 0


@pytest.mark.parametrize('price, quantity', [(-1, 1), (1, -1)])
def test_negative_values_rejected(price, quantity):
    with pytest.raises(ValueError):
        price_with_discount(price, quantity)


@pytest.mark.parametrize('total, express, cost', [(50, False, 5.0), (50, True, 15.0), (100, False, 0.0), (150, True, 10.0)])
def test_shipping(total, express, cost):
    assert shipping(total, express) == cost
"""
# --- testpilot/feedback.py ---
"""Turn a coverage report into instructions the model can act on, and wire the real toolbox."""
from pathlib import Path

from testpilot.runner import RunResult, run_tests
from testpilot.tools import ToolBox


def missing_report(report: dict, module_file: str, source: str, limit: int = 40) -> str:
    """Missed lines and branches of one module, with the source text of each line."""
    entry = next((v for k, v in report.get("files", {}).items() if k.endswith(module_file)), None)
    if entry is None:
        return f"{module_file} was not imported by any test."
    lines = source.splitlines()
    out = [f"{module_file}: {entry['summary']['percent_covered']:.0f}% covered."]
    if entry["missing_lines"]:
        out.append("Lines never run:")
        out += [f"  {n}: {lines[n - 1].strip()}" for n in entry["missing_lines"][:limit]]
    branches = entry.get("missing_branches", [])
    if branches:
        out.append("Branches never taken:")
        for start, end in branches[:limit]:
            target = "exit" if end < 0 else f"line {end}"
            out.append(f"  line {start} -> {target}: {lines[start - 1].strip()}")
    if len(out) == 1:
        out.append("Every line and branch is covered.")
    return "\n".join(out)


def make_toolbox(project: Path, module: str, timeout: float = 60, guard=None) -> ToolBox:
    """A ToolBox whose run_tests uses the real runner and whose get_coverage reuses the last run."""
    last: dict[str, RunResult] = {}
    source_file = project / f"{module}.py"

    def run() -> dict:
        last["result"] = run_tests(project, module, timeout)
        return last["result"].to_dict()

    def coverage() -> dict:
        if "result" not in last:
            run()
        return {"report": missing_report(last["result"].report, f"{module}.py", source_file.read_text())}

    return ToolBox(project, run_tests=run, get_coverage=coverage, guard=guard)


if __name__ == "__main__":
    import tempfile

    from testpilot.samples import PRICING, PRICING_TESTS_PARTIAL

    with tempfile.TemporaryDirectory() as tmp:
        project = Path(tmp)
        (project / "pricing.py").write_text(PRICING)
        box = make_toolbox(project, "pricing")
        box.dispatch("write_test", {"name": "test_pricing.py", "content": PRICING_TESTS_PARTIAL})
        print(box.dispatch("run_tests", {}) | {"output_tail": "..."})
        print(box.dispatch("get_coverage", {})["report"])
