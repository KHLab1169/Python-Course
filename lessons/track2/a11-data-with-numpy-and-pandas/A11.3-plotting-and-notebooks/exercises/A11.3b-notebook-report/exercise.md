# Notebook report

Turn the analysis into a notebook that runs top to bottom and reads as a story.

## Hints

- A good notebook reads like a short report: question at the top, then data, cleaning, analysis and charts, and a conclusion that answers the question.
- Write it as a .py file with '# %%' cell markers ('# %% [markdown]' for text cells). VS Code and Jupyter (with jupytext) open it as a notebook, and it stays easy to diff in git.
- Prove it runs top to bottom: restart the kernel and run all, or run the file as a plain script. Hidden state from cells run out of order is the classic notebook bug.

## Explanation

The percent format gives you notebook cells and a plain text file in one, so the report diffs cleanly in git and runs in CI as a script. The narrative cells state the question and the decision it informs, and the conclusion is computed rather than typed, so it stays true if the data changes. The asserts near the top stop the report early when the input is bad, before anyone reads a chart built on it.

## Checklist

- Turn the analysis into a notebook that runs top to bottom and reads as a story
- Restart and run all goes from top to bottom without errors
- It opens with the question and ends with a conclusion that answers it
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
