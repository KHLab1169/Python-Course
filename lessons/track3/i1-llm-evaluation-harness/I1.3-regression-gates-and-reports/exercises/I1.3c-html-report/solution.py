
# --- src/evalbench/report.py ---
"""Self-contained HTML report: summary, diff against baseline, worst cases."""
from html import escape

from evalbench.runner import CaseResult, summarize

CSS = ("body{font:14px system-ui;margin:2rem;max-width:960px}table{border-collapse:collapse;width:100%}"
       "td,th{border-bottom:1px solid #ddd;padding:6px;text-align:left}.up{color:#1d7448}.down{color:#b3261e}")


def _row(cells: list[str]) -> str:
    return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


def render_html(results: list[CaseResult], baseline_summary: dict[str, float] | None = None,
                title: str = "Evaluation report", worst: int = 5) -> str:
    summary = summarize(results)
    rows = []
    for metric, value in summary.items():
        diff = ""
        if baseline_summary and metric in baseline_summary:
            d = value - baseline_summary[metric]
            cls = "up" if d > 0 else "down" if d < 0 else ""
            diff = f'<span class="{cls}">{d:+.3f}</span>'
        rows.append(_row([escape(metric), f"{value:.3f}", diff]))

    def mean(r: CaseResult) -> float:
        return sum(r.scores.values()) / len(r.scores)

    worst_rows = [
        _row([escape(r.case_id), escape(r.question), escape(r.answer), f"{mean(r):.2f}", escape(r.note)])
        for r in sorted(results, key=mean)[:worst]
    ]
    return (f"<!doctype html><meta charset=utf-8><title>{escape(title)}</title><style>{CSS}</style>"
            f"<h1>{escape(title)}</h1><p>{len(results)} cases</p>"
            "<h2>Summary</h2><table><tr><th>Metric</th><th>Score</th><th>vs baseline</th></tr>"
            + "".join(rows) + "</table>"
            f"<h2>Worst {worst} cases</h2><table><tr><th>Case</th><th>Question</th><th>Answer</th>"
            "<th>Mean</th><th>Judge note</th></tr>" + "".join(worst_rows) + "</table>")

# --- tests/test_report.py ---
from pathlib import Path

from evalbench.report import render_html
from evalbench.runner import CaseResult


def test_report_has_diff_and_escapes_text(tmp_path: Path) -> None:
    results = [
        CaseResult("ret-01", "Return window?", "30 days.", {"facts": 1.0, "source": 1.0}),
        CaseResult("ref-01", "CEO salary?", "<script>alert(1)</script>", {"facts": 1.0, "source": 0.0}),
    ]
    html = render_html(results, baseline_summary={"facts": 1.0, "source": 1.0})
    (tmp_path / "report.html").write_text(html)
    assert '<span class="down">-0.500</span>' in html
    assert "<script>" not in html and "&lt;script&gt;" in html
    assert html.index("ref-01") < html.index("ret-01")   # worst case listed first