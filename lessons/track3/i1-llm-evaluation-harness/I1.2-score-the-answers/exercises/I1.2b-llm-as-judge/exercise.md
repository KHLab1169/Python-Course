# LLM as judge

Ask a model to grade correctness and grounding against a rubric, return JSON validated with Pydantic, and retry on malformed output.

## Hints

- Put the rubric in the system prompt with concrete anchors for the scale (what a 5, a 3 and a 1 look like) and the exact JSON shape you expect.
- Validate the reply with a Pydantic model that has range limits. When validation fails, add the bad reply and a short correction message to the conversation and ask again.
- Give up after a fixed number of retries with a clear error instead of looping forever. Test it with FakeLLM(script=[...]) returning prose, then out-of-range JSON, then valid JSON.

## Explanation

This builds on I1.1b. An LLM judge can grade things string matching cannot, such as whether every claim is supported by the context, but its output must be treated like untrusted input: parse it, validate it, and retry with specific feedback. Anchored rubrics reduce score drift between runs. Spot-check the judge against your own grading on a sample; an unvalidated judge is the most common silent failure in eval pipelines.

## Checklist

- Ask a model to grade correctness and grounding against a rubric, return JSON validated with Pydantic, and retry on malformed output
- The rubric says what a 5, a 3 and a 1 look like, and the JSON is validated with range limits
- A malformed reply is retried with the error in the prompt, then given up on after a fixed number of tries
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
