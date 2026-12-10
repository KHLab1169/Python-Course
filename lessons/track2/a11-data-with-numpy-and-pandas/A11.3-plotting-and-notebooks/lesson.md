# Plotting and notebooks

matplotlib basics, choosing a chart, labelling, and notebooks as reports.

## Idea

A chart should answer one question at a glance. Start from the question and pick the form that fits: **change over time** → line chart; **comparing categories** → bar chart (horizontal when labels are long, sorted by value); **distribution** of one variable → histogram or box plot; **relationship** between two variables → scatter plot. Pie charts are hard to read beyond two or three slices; a bar chart almost always works better.

**matplotlib** draws them. The object-oriented style is clearest: `fig, ax = plt.subplots()`, draw on `ax`, then set a title that states the finding ("Sales doubled after the price cut", not "Sales"), axis labels with units, and remove clutter (unnecessary gridlines, legends for single series, the top and right borders). pandas has a `.plot()` method that wraps matplotlib for quick looks. Save with `fig.savefig("chart.png", dpi=150, bbox_inches="tight")`.

**Notebooks** (Jupyter, VS Code) mix code, output, charts and prose, which makes them excellent for exploring data and for reports. They also have traps: cells run out of order leave hidden state, so a notebook that works for you may fail for others. Before sharing, restart the kernel and run all cells top to bottom; move reusable logic into `.py` modules that the notebook imports.

## How

- Question first; then line (time), bar (categories), histogram/box (distribution), scatter (relationship).
- `fig, ax = plt.subplots(figsize=(8, 4))`; `ax.plot`, `ax.bar`/`ax.barh`, `ax.hist`, `ax.scatter`.
- Title states the finding; label axes with units; sort bars; remove chart junk.
- `ax.spines[["top", "right"]].set_visible(False)`; `ax.annotate` for the key point.
- `fig.savefig(path, dpi=150, bbox_inches="tight")`; `matplotlib.use("Agg")` in scripts without a screen.
- Notebooks: restart and run all before sharing; keep logic in modules.

## Common mistakes

**Choosing the chart type before the question.** Decide what the reader should learn, then pick the form.

**Titles that just name the data.** State the finding.

**Sharing notebooks that only work in one run order.** Restart and run all first.

## Key points

- Match the chart to the question: line, bar, histogram/box, scatter.
- Titles state findings; label axes with units; remove clutter.
- matplotlib's object-oriented style; pandas `.plot` for quick looks.
- Notebooks are great reports once they run cleanly top to bottom.
