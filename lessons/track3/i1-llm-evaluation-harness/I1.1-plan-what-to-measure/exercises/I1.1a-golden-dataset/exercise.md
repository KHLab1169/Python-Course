# Golden dataset

Write a JSONL file of 15 test cases for a small document set: question, expected key facts, source document, and whether the bot should refuse.

## Hints

- Write three short documents first, then write questions whose answers are in exactly one document. Each answerable case needs the key facts a correct answer must contain and the document it comes from.
- Include cases where the right behaviour is to refuse because the documents do not say. A bot that answers everything confidently fails those, and that is one of the most important things to measure.
- Validate the file on load with a Pydantic model and a model_validator that checks consistency: refusal cases have no facts or source, answerable ones have both. Report the line number of any bad line.

## Explanation

A golden dataset is the evaluation equivalent of a test plan: each case states the input and what a correct result must contain. Key facts are deliberately short so different correct wordings still pass. The common mistake is leaving out refusal cases; a system that never says 'I don't know' looks perfect on answerable questions and invents answers in production.

## Checklist

- Write a JSONL file of 15 test cases for a small document set: question, expected key facts, source document, and whether the bot should refuse
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
