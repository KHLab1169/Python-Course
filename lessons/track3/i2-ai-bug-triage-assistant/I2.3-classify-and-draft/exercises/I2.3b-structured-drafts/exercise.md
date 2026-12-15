# Structured drafts

Ask an LLM for title, steps, expected and actual results as JSON validated with Pydantic, with a fallback when validation fails.

## Hints

- Put every provider behind an LLMClient Protocol with one method, complete(prompt) -> str, and write a FakeLLM that returns scripted answers so you can test retries and fallbacks.
- Ask for JSON only, extract the first {...} block from the reply, and validate it with a Pydantic model. On failure, retry once and include the validation error in the new prompt.
- If the retry also fails, build a plain draft from the report itself so the pipeline never crashes, and record which path produced the draft.

## Explanation

Validation turns model output into a typed object or a clear error, and feeding that error back on the retry usually fixes the reply. The heuristic fallback means a bad response degrades quality instead of stopping triage, and the source field lets you count how often each path happens. A common mistake is calling json.loads on the raw reply, which breaks as soon as the model wraps its JSON in a code fence or adds a sentence before it.

## Checklist

- Ask an LLM for title, steps, expected and actual results as JSON validated with Pydantic, with a fallback when validation fails
- A FakeLLM test covers a good reply, a bad reply fixed on retry, and the fallback
- The fallback is marked as one, so it isn't mistaken for a model answer
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
