
# --- examples/rag_bot.py ---
"""A tiny RAG bot to evaluate: TF-IDF retrieval plus any LLMClient."""
import re
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from evalbench.llm import FakeLLM, LLMClient
from evalbench.runner import Answer

PROMPT_V1 = ("Answer only from the context. Cite the file like [source: name.md]. "
             "If the context does not contain the answer, say you don't know.")
PROMPT_V2 = "Answer only from the context in one friendly sentence."   # forgot citations
STOP = {"a", "an", "the", "i", "do", "is", "are", "to", "my", "of", "for", "how", "what", "can",
        "you", "your", "and", "on", "in", "by", "be", "it", "if", "with", "which", "much", "does"}


class TinyRAG:
    def __init__(self, docs_dir: Path, llm: LLMClient, prompt: str = PROMPT_V1,
                 k: int = 2, min_score: float = 0.1) -> None:
        self.chunks: list[tuple[str, str]] = []
        for path in sorted(docs_dir.glob("*.md")):
            for line in path.read_text().splitlines():
                if line.strip() and not line.startswith("#"):
                    self.chunks.append((path.name, line.strip()))
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.matrix = self.vectorizer.fit_transform([text for _, text in self.chunks])
        self.llm, self.prompt, self.k, self.min_score = llm, prompt, k, min_score

    def retrieve(self, question: str) -> list[tuple[str, str]]:
        scores = cosine_similarity(self.vectorizer.transform([question]), self.matrix)[0]
        ranked = scores.argsort()[::-1][: self.k]
        return [self.chunks[i] for i in ranked if scores[i] >= self.min_score]

    def __call__(self, question: str) -> Answer:
        hits = self.retrieve(question)
        context = "\n".join(f"[{name}] {text}" for name, text in hits)
        user = f"Context:\n{context or '(no relevant context)'}\n\nQuestion: {question}"
        text = self.llm.complete([{"role": "user", "content": user}], system=self.prompt)
        cited = sorted(set(re.findall(r"\[source: ([\w.-]+)\]", text)))
        return Answer(text, cited, context)


def grounded_fake(system: str, user: str) -> str:
    """Scripted stand-in for a real model: picks the best context line, cites it if told to."""
    context, question = user.split("\n\nQuestion: ")
    words = {w for w in re.findall(r"[a-z0-9$]+", question.lower()) if w not in STOP}
    best, best_overlap = None, 0
    for line in context.splitlines()[1:]:
        if m := re.match(r"\[(.+?)\] (.*)", line):
            overlap = len(words & set(re.findall(r"[a-z0-9$]+", m.group(2).lower())))
            if overlap > best_overlap:
                best, best_overlap = m, overlap
    if best is None or best_overlap < 2:
        return "I don't know based on these documents."
    cite = f" [source: {best.group(1)}]" if "Cite" in system else ""
    return best.group(2) + cite


def make_bot(docs_dir: Path, prompt: str = PROMPT_V1) -> TinyRAG:
    return TinyRAG(docs_dir, FakeLLM(responder=grounded_fake), prompt)

# --- examples/demo.py ---
"""Evaluate prompt v1, save it as the baseline, then catch the v2 regression."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "examples"))

from rag_bot import PROMPT_V1, PROMPT_V2, make_bot  # noqa: E402

from evalbench.baseline import gate, save_run  # noqa: E402
from evalbench.dataset import load_cases  # noqa: E402
from evalbench.report import render_html  # noqa: E402
from evalbench.runner import format_table, run_suite, summarize  # noqa: E402

cases = load_cases(ROOT / "data" / "golden.jsonl")
out = ROOT / "runs"
out.mkdir(exist_ok=True)

v1 = run_suite(cases, make_bot(ROOT / "data" / "docs", PROMPT_V1))
print("Prompt v1\n" + format_table(v1))
base = save_run(v1, out / "baseline.json")

v2 = run_suite(cases, make_bot(ROOT / "data" / "docs", PROMPT_V2))
save_run(v2, out / "current.json")
(out / "report.html").write_text(render_html(summarize(v2), base["summary"], v2, "Prompt v2 vs v1"))

print("\nPrompt v2 against the v1 baseline")
code = gate(out / "current.json", out / "baseline.json")
print(f"exit code {code}; report written to runs/report.html")
