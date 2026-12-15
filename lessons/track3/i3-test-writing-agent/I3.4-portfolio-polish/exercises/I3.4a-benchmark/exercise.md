# Benchmark

Run the agent on three sample modules and record coverage, mutation score, steps and cost in a table.

## Hints

- Describe each benchmark case as a module name, the module's source, and anything else the run needs. Build a fresh project in a temporary folder for every case.
- For each case, run the agent with the guard and a RunLog, then run the mutation tester on what it wrote, and collect coverage, mutation score, steps, tokens, cost and stop reason.
- Take a make_model function as a parameter: the demo passes scripted models so it runs offline, and the real benchmark passes lambda case: AnthropicModel().

## Explanation

Each case gets a fresh project so runs cannot affect each other, and the same harness serves both the offline demo and the real benchmark through make_model. Reporting mutation score next to coverage shows whether the agent's tests catch bugs or just execute lines; in the demo the stack tests stop below the coverage target because nothing fills the stack to its limit, which is exactly the kind of result worth showing honestly. A common mistake is benchmarking on the modules you tuned the prompt on; keep a few held-out modules for the numbers you publish.

## Checklist

- Run the agent on three sample modules and record coverage, mutation score, steps and cost in a table
- Each module runs in its own fresh project
- The table has coverage, mutation score, steps and cost for each module
- pytest passes on a fresh clone
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
