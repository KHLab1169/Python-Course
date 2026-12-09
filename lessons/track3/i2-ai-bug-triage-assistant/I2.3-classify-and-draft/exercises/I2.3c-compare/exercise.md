# Compare

Compare the classifier with zero-shot LLM labelling on the test set and write up the trade-offs.

## Hints

- Write a zero-shot prompt that asks only for component and severity as JSON, and validate it with a small Pydantic model.
- Run the trained classifier and the LLM over the same test reports and compute accuracy for each field. Count the LLM calls too, because each one costs money and time.
- Without an API key, use a FakeLLM with a keyword-based responder as a clearly labelled stand-in; set TRIAGE_LLM=anthropic to run the same code against a real model.

## Explanation

Running both approaches on the same test reports is the only fair comparison, and counting calls and invalid replies puts cost and reliability next to accuracy. The keyword stand-in only lets the code run offline; its numbers say nothing about real models, so rerun with a real provider before writing anything up. A common mistake is giving the LLM more context than the classifier saw, such as the duplicate note, which makes the comparison unfair.

## Checklist

- Compare the classifier with zero-shot LLM labelling on the test set and write up the trade-offs
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
