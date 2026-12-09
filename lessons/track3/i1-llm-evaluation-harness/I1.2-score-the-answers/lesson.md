# Score the answers

Combine cheap deterministic checks with an LLM judge, and make the judge's output reliable.

## Idea

Scoring answers combines two kinds of checks. **Deterministic checks** are cheap, fast and perfectly repeatable: required facts present (case-insensitive, sometimes with alternatives such as "30 days" or "thirty days"), forbidden content absent, length limits, valid JSON when JSON is required, cited sources among the expected ones. Run them first and on everything.

Some qualities need judgement: is the answer actually correct and grounded in the documents, or just using the right words? For those, an **LLM judge** reads the question, the reference facts and the answer, and returns a structured verdict. Judges are useful but unreliable unless constrained. Give them a precise **rubric** (what a 1, 3 and 5 mean), ask for **JSON** matching a schema, and validate the output with Pydantic; models sometimes wrap JSON in prose or code fences, so extract the object first, and retry once with the validation error if it is still invalid. Ask for the reasoning before the score, which improves consistency.

Then check the judge itself. Score a sample of answers by hand and measure **agreement** with the judge; known biases include favouring longer answers and answers that resemble the judge's own style. A judge you have not validated is just another unverified model.

## How

- Deterministic first: must_include, must_not_include, length, format, citations.
- Judge prompt: rubric with anchored levels, question, reference facts, answer, required JSON schema.
- Parse: extract the first `{...}`, validate with a Pydantic model, retry once on failure.
- Reasoning before score; temperature 0 for judges.
- Validate the judge against human labels; report agreement.

## Common mistakes

**Using an LLM judge for what a string check can do.** Slower, costlier and less reliable.

**Trusting raw judge output.** Validate against a schema and retry with the error.

**Never checking the judge against humans.** Measure agreement before relying on its scores.

## Key points

- Deterministic checks first: cheap, fast, repeatable.
- LLM judges need anchored rubrics, JSON schemas and validation.
- Extract, validate, retry once with the error.
- Validate the judge against human labels.
