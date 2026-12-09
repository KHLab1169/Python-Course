# Plan what to measure

Decide what good answers look like, build a golden dataset, and hide every model provider behind one small interface with a fake model for tests.

## Idea

This AI portfolio project is an **LLM evaluation harness**: a tool that measures how well a language-model application answers questions, and catches regressions when someone changes the prompt, the model or the retrieval. It is the testing discipline of QA applied to AI systems, and it is in high demand, because "it seemed fine when I tried a few questions" is not a quality bar.

Start by defining **what good looks like** for your application. For a support bot: answers are correct, grounded in the provided documents (no invented policies), complete, and appropriately brief; it refuses questions outside its scope. Turn that into a **golden dataset**: 30 to 100 realistic questions, each with the facts a correct answer must contain, facts it must not contain, and for retrieval systems the source documents that should be used. Include easy cases, edge cases, out-of-scope questions and known past failures. The dataset is versioned with the code, because it is the specification.

Then isolate the model behind **one small interface** (a Protocol with a `complete(prompt) -> str` method). Real providers (Anthropic, OpenAI, a local model) implement it, and so does a **fake model** that returns scripted answers. The fake makes the harness itself testable in milliseconds, offline and for free; only real evaluation runs call the paid API.

## How

- Write quality criteria: correct, grounded, complete, concise, refuses out-of-scope.
- Golden dataset (JSONL): question, must_include, must_not_include, expected_sources, tags.
- Cover easy, edge, out-of-scope and past-failure cases; version it in git.
- `class LLMClient(Protocol): def complete(self, prompt: str) -> str: ...`.
- A `FakeModel` with scripted answers for testing the harness.
- Keep API keys in the environment; never in the dataset or code.

## Common mistakes

**Judging quality by trying a few questions by hand.** Write a golden dataset with explicit criteria.

**Datasets of only easy questions.** Include edge cases, out-of-scope and past failures.

**Calling a paid API in unit tests.** Slow, flaky and expensive. Use a fake behind the same interface.

## Key points

- Define quality criteria first; encode them in a versioned golden dataset.
- Validate dataset files on load; track coverage by tag.
- Hide providers behind one small interface.
- A fake model makes the harness testable offline and free.
