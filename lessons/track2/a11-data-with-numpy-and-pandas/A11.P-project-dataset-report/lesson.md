# Project: dataset report

An analysis someone else can rerun.

## Idea

The project is a **dataset report**: pick a public dataset you find interesting (city open data, weather records, a sports league, transit ridership), ask three or four concrete questions, and produce an analysis that **someone else can rerun** from scratch and get the same numbers and charts.

Reproducibility shapes the structure. A single script (or a notebook backed by modules) runs the whole pipeline in order: **get** the raw data (download once, keep it in `raw/` untouched), **clean** it into a tidy table with documented decisions (which rows were dropped and why), **analyse** to answer each question, and **report**: write charts and a summary table to `results/`. Each stage is a function, so stages can be tested and rerun independently. Pin package versions, fix random seeds, and never edit data by hand: every change happens in code.

The write-up (README or notebook) states each question, the answer with the chart that shows it, and the **limitations**: what the data cannot tell you, gaps, and biases. Honest caveats make an analysis more credible, not less.

## How

- Folders: `raw/` (never edited), `results/` (generated), `analysis.py` or a notebook plus `src/` modules.
- Pipeline functions: `get_raw()`, `clean(df)`, one function per question, `write_report()`.
- Log cleaning decisions with counts (rows dropped, values fixed).
- Pin versions in requirements or a lock file; set random seeds.
- README: questions, answers with charts, how to rerun, limitations.

## Common mistakes

**Editing raw data by hand.** Nobody can reproduce it. Clean in code and keep the raw file untouched.

**Hidden cleaning steps.** Readers cannot judge the results. Log every decision with counts.

**Conclusions beyond what the data supports.** State the limitations.

## Key points

- Ask concrete questions; answer each with a number and a chart.
- Pipeline: get → clean → analyse → report, each a function; raw data never edited.
- Reproducible: one command reruns everything; pinned versions and seeds.
- Document cleaning decisions and limitations honestly.
