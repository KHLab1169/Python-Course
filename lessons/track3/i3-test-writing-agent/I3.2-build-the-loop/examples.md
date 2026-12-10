# Examples for I3.2

## Worked example: The smallest possible tool-use loop

Every agent is this loop: ask the model, run the tools it asks for, append the results, repeat until it stops or you stop it. The step limit is what keeps a confused model from running forever.

## Example 1: The agent loop with a scripted model, guards and error handling

The scripted model stands in for a real one so the loop's mechanics are visible. The syntax error came back as a tool result marked as an error, and the "model" fixed it on the next step instead of the loop crashing. The run stopped as soon as coverage met the target, before the step limit.

## Example 2: Summarising pytest results for the model's context

Instead of pasting pytest's full output into the conversation, the agent sends a compact summary: counts, one line per failure with its location, and the source lines never executed. Here that points the model at the wrong expectation (the over-100 discount) and at line 3, the ValueError branch no test has reached yet.
