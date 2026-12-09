# Examples for I3.1

## Worked example: Running untrusted code with a time limit

An agent will run code you did not write. A separate process with a timeout means an infinite loop or a crash costs you one tool result, not the whole run.

## Example 1: Running untrusted code safely: own folder, time limit, clean environment

Each run happens in a fresh scratch folder as a separate process. The infinite loop was killed by the timeout instead of hanging the agent, and the API key in the parent's environment was invisible to the generated code because the child got a minimal environment. `-I` (isolated mode) also ignores user site-packages and environment variables like PYTHONPATH.

## Example 2: Tool definitions with schemas, validated before execution

Each tool's input is a Pydantic model whose JSON schema is sent to the model, and every call is validated before it runs. The path pattern only allows `tests/test_*.py`, so an attempt to write outside the scratch folder is rejected, and unknown tools are refused. The errors go back to the model so it can correct itself.
