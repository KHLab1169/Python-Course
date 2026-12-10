# Agent loop

Implement the loop with message history, a maximum number of steps and a token budget, using the provider interface.

## Hints

- Hide the provider behind a ChatModel Protocol with chat(system, messages, tools) returning a Reply that holds text, tool calls and token counts. A ScriptedModel that returns prepared replies makes the loop testable.
- Keep the history in the provider's message shape: the assistant turn holds text and tool_use blocks, and the next user turn holds one tool_result block per call, matched by tool_use_id.
- Stop for four reasons and say which: the model stopped calling tools, the target was reached (all tests green and coverage at or above target), the token budget ran out, or the step limit was hit.

## Explanation

The Protocol keeps provider details in one adapter, so the loop and every test run against ScriptedModel without a key. Tool results go back with the matching tool_use_id because providers reject a history where a tool call has no result. Naming the stop reason makes runs debuggable and lets a benchmark count how often each happens. A common mistake is checking only max_steps: a model that writes huge files can burn through a budget in three steps, so tokens need their own limit.

## Checklist

- Implement the loop with message history, a maximum number of steps and a token budget, using the provider interface
- It runs from a fresh start without errors
- It handles awkward input (empty, wrong type, missing file) with a clear message instead of a crash
- The code is split into functions with clear names, and has no leftover debug prints
- pytest passes on a fresh clone
