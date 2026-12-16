# --- testpilot/mutate.py ---
"""A small mutation tester: do the tests notice when the code is wrong?"""
import ast
import os
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SWAPS: dict[type, type] = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.Div, ast.Div: ast.Mult,
                           ast.Lt: ast.GtE, ast.GtE: ast.Lt, ast.Gt: ast.LtE, ast.LtE: ast.Gt,
                           ast.Eq: ast.NotEq, ast.NotEq: ast.Eq, ast.And: ast.Or, ast.Or: ast.And}


@dataclass(frozen=True)
class Mutant:
    line: int
    change: str
    source: str


def _sites(tree: ast.AST) -> list[tuple[Any, int | None]]:
    found: list[tuple[Any, int | None]] = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.BinOp, ast.BoolOp, ast.AugAssign)) and type(node.op) in SWAPS:
            found.append((node, None))
        elif isinstance(node, ast.Compare):
            found += [(node, i) for i, op in enumerate(node.ops) if type(op) in SWAPS]
    return found


def mutants(source: str) -> list[Mutant]:
    """One mutant per operator site, each differing from the original in exactly one place."""
    out = []
    for k in range(len(_sites(ast.parse(source)))):
        tree = tree if k else ast.parse(source)
        node, index = _sites(tree)[k]
        if index is None:
            old = node.op
            node.op = SWAPS[type(old)]()
            new = node.op
        else:
            old = node.ops[index]
            node.ops[index] = new = SWAPS[type(old)]()
        out.append(Mutant(node.lineno, f"{type(old).__name__} -> {type(new).__name__}", ast.unparse(tree)))
    return out


def mutation_score(project: Path, module: str, timeout: float = 30) -> tuple[float, list[Mutant]]:
    """Share of mutants the tests kill, and the mutants that survived."""
    all_mutants = mutants((project / f"{module}.py").read_text())
    survivors = []
    env = {"PATH": os.environ.get("PATH", ""), "PYTHONDONTWRITEBYTECODE": "1"}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "project"
        shutil.copytree(project, work, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
        for mutant in all_mutants:
            (work / f"{module}.py").write_text(mutant.source)
            try:
                proc = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider"],
                                      cwd=work, capture_output=True, timeout=timeout, env=env | {"PYTHONPATH": str(work)},
                                      check=False)
                killed = proc.returncode != 0
            except subprocess.TimeoutExpired:
                killed = True  # a mutant that hangs the tests is also caught
            if not killed:
                survivors.append(mutant)
    total = len(all_mutants)
    return ((total - len(survivors)) / total if total else 1.0), survivors


if __name__ == "__main__":
    from testpilot.samples import PRICING, PRICING_TESTS_FULL, PRICING_TESTS_PARTIAL

    print(f"{len(mutants(PRICING))} mutants of pricing.py")
    for label, tests in (("full tests", PRICING_TESTS_FULL), ("partial tests", PRICING_TESTS_PARTIAL)):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            (project / "pricing.py").write_text(PRICING)
            (project / "tests").mkdir()
            (project / "tests" / "test_pricing.py").write_text(tests)
            score, survivors = mutation_score(project, "pricing")
            print(f"{label}: mutation score {score:.0%}, {len(survivors)} survived")
            for m in survivors[:3]:
                print(f"   survived: line {m.line}, {m.change}")
