# Build the loop

The core loop: send context, handle tool calls, feed results back, stop at the target or the limit.

## Idea

The core **agent loop** is short. Keep a list of messages. Send it, with the tool definitions, to the model. If the reply asks for tool calls, execute each one, append the results as tool-result messages, and loop. If the reply is a final answer (or the model calls `finish`), stop. Most provider APIs follow this shape: Anthropic's Messages API returns `tool_use` blocks and expects `tool_result` blocks back, each matched by an id.

Around that core sit the safeguards. A **step counter** stops runaway loops; a **budget** tracks tokens and cost; a **progress check** compares coverage after each test run and stops if two iterations bring no improvement. Tool errors are not exceptions that kill the loop: they become tool results with `is_error`, so the model can read "SyntaxError on line 4" and fix it.

Context management matters as loops grow. Summarise tool results (the coverage percentage and the failing test names, not the whole log), keep the latest version of each test file instead of every draft, and include the **missing line numbers** from coverage so the model targets untested code. Log every step (prompt size, tool calls, results, coverage) to a JSONL file: it is how you debug the agent and later show how it reached its result.

## How

- Loop: send messages + tools → handle tool calls → append results → repeat until final answer.
- Match each tool result to its call id; errors returned with `is_error`, not raised.
- Guards: max steps, token/cost budget, stop after N iterations without progress.
- Summarise results: coverage %, missing lines, failing tests with short messages.
- Log every step to JSONL for debugging and reporting.

## Common mistakes

**Raising on tool errors.** The loop dies on the first typo. Return errors as tool results.

**Unbounded context growth.** Costs rise and quality drops. Summarise and keep only the latest drafts.

**No step log.** You cannot debug or explain the agent's behaviour. Log every step.

## Key points

- The loop: send, execute tool calls, return results by id, repeat until done.
- Guards: steps, budget, progress.
- Tool errors are results the model can fix.
- Summaries with coverage and missing lines keep the agent focused; log everything.
