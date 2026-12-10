
# --- src/evalbench/runner.py ---
"""Run every case through the system under test and score it."""
from collections.abc import Callable
from dataclasses import dataclass, field

from evalbench.dataset import Case
from evalbench.judge import judge
from evalbench.llm import LLMClient
from evalbench import metrics


@dataclass
class Answer:
    text: str
    sources: list[str] = field(default_factory=list)   # documents the answer cites
    context: str = ""                                  # what the bot was shown


System = Callable[[str], Answer]


@dataclass
class CaseResult:
    case_id: str
    question: str
    answer: str
    scores: dict[str, float]
    note: str = ""


def score_case(case: Case, ans: Answer, judge_llm: LLMClient | None = None) -> CaseResult:
    scores = {
        "facts": metrics.fact_recall(ans.text, case.facts),
        "source": metrics.source_correct(ans.sources, case.source),
        "refusal": metrics.refusal_correct(ans.text, case.should_refuse),
        "length": metrics.length_ok(ans.text),
    }
    note = ""
    if judge_llm is not None and not case.should_refuse:
        v = judge(judge_llm, case.question, case.facts, ans.text, ans.context)
        scores["judge"] = (v.correctness - 1) / 4
        scores["grounded"] = float(v.grounded)
        note = v.reason
    return CaseResult(case.id, case.question, ans.text, scores, note)


def run_suite(cases: list[Case], system: System, judge_llm: LLMClient | None = None) -> list[CaseResult]:
    return [score_case(c, system(c.question), judge_llm) for c in cases]


def summarize(results: list[CaseResult]) -> dict[str, float]:
    names = sorted({k for r in results for k in r.scores})
    out = {}
    for name in names:
        vals = [r.scores[name] for r in results if name in r.scores]
        out[name] = round(sum(vals) / len(vals), 3)
    return out


def format_table(results: list[CaseResult]) -> str:
    names = sorted({k for r in results for k in r.scores})
    lines = [f"{'case':<8} " + " ".join(f"{n:>8}" for n in names)]
    for r in results:
        cells = " ".join(f"{r.scores[n]:>8.2f}" if n in r.scores else f"{'-':>8}" for n in names)
        lines.append(f"{r.case_id:<8} {cells}")
    summary = summarize(results)
    lines.append(f"{'MEAN':<8} " + " ".join(f"{summary[n]:>8.2f}" for n in names))
    return "\n".join(lines)

# --- tests/test_runner.py ---
from pathlib import Path

from evalbench.dataset import load_cases
from evalbench.llm import FakeLLM
from evalbench.runner import Answer, format_table, run_suite, summarize

CASES = load_cases(Path(__file__).parent.parent / "data" / "golden.jsonl")


def toy_bot(question: str) -> Answer:
    """Knows only the return policy; everything else gets a refusal."""
    llm = FakeLLM(rules=[(r"return a bike", "You have 30 days. [source: returns.md]")])
    text = llm.complete([{"role": "user", "content": question}])
    return Answer(text, ["returns.md"] if "returns.md" in text else [])


def test_suite_runs_and_summarizes() -> None:
    results = run_suite(CASES, toy_bot)
    assert len(results) == 15
    s = summarize(results)
    assert s["refusal"] == round(5 / 15, 3)   # 3 correct refusals + 2 answered return questions
    print("\n" + format_table(results))


def test_judge_scores_answerable_cases_only() -> None:
    judge_llm = FakeLLM(default='{"correctness": 3, "grounded": false, "reason": "vague"}')
    results = run_suite(CASES[:1] + CASES[-1:], toy_bot, judge_llm)
    assert "judge" in results[0].scores and "judge" not in results[1].scores
    assert results[0].scores["judge"] == 0.5