# --- src/evalbench/baseline.py ---
"""Save runs and fail when a new run regresses against the baseline."""
import argparse
import json
from pathlib import Path

from evalbench.runner import CaseResult, summarize


def save_run(results: list[CaseResult], path: Path) -> dict:
    data = {"summary": summarize(results), "cases": {r.case_id: r.scores for r in results}}
    path.write_text(json.dumps(data, indent=2) + "\n")
    return data


def diff_runs(current: dict, baseline: dict, max_drop: dict[str, float] | None = None,
            default_drop: float = 0.05) -> tuple[list[str], list[str]]:
    """Return (regressions that fail the gate, cases that got worse, for information)."""
    max_drop = max_drop or {}
    regressions = []
    for metric, base in baseline["summary"].items():
        cur = current["summary"].get(metric)
        if cur is None:
            regressions.append(f"{metric}: missing from the current run")
        elif base - cur > max_drop.get(metric, default_drop):
            regressions.append(f"{metric}: {base:.3f} -> {cur:.3f} ({cur - base:+.3f})")
    worse = []
    for case_id, base_scores in baseline["cases"].items():
        cur_scores = current["cases"].get(case_id, {})
        dropped = [m for m, v in base_scores.items() if cur_scores.get(m, 0.0) < v - 0.5]
        if dropped:
            worse.append(f"{case_id}: {', '.join(dropped)}")
    return regressions, worse


def gate(current_path: Path, baseline_path: Path, default_drop: float = 0.05) -> int:
    current = json.loads(current_path.read_text())
    baseline = json.loads(baseline_path.read_text())
    regressions, worse = diff_runs(current, baseline, default_drop=default_drop)
    for line in worse:
        print(f"worse      {line}")
    for line in regressions:
        print(f"REGRESSION {line}")
    print("gate: FAIL" if regressions else "gate: pass")
    return 1 if regressions else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="evalbench-gate")
    ap.add_argument("current", type=Path)
    ap.add_argument("baseline", type=Path)
    ap.add_argument("--max-drop", type=float, default=0.05)
    args = ap.parse_args(argv)
    return gate(args.current, args.baseline, args.max_drop)


if __name__ == "__main__":
    raise SystemExit(main())

# --- tests/test_baseline.py ---
from pathlib import Path

from evalbench.baseline import diff_runs, gate, save_run
from evalbench.runner import CaseResult


def run(facts: float, source: float) -> list[CaseResult]:
    return [CaseResult("ret-01", "q", "a", {"facts": facts, "source": source}),
            CaseResult("ret-02", "q", "a", {"facts": 1.0, "source": 1.0})]


def test_small_drop_passes_big_drop_fails(tmp_path: Path, capsys) -> None:
    base = save_run(run(1.0, 1.0), tmp_path / "baseline.json")
    ok = save_run(run(0.95, 1.0), tmp_path / "ok.json")
    bad = save_run(run(1.0, 0.0), tmp_path / "bad.json")

    assert diff_runs(ok, base)[0] == []
    regressions, worse = diff_runs(bad, base)
    assert regressions == ["source: 1.000 -> 0.500 (-0.500)"]
    assert worse == ["ret-01: source"]

    assert gate(tmp_path / "ok.json", tmp_path / "baseline.json") == 0
    assert gate(tmp_path / "bad.json", tmp_path / "baseline.json") == 1
    assert "gate: FAIL" in capsys.readouterr().out
