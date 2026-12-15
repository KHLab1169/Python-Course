# TypedDict and Literal

Model a JSON payload with TypedDict and restrict a mode argument with Literal.

## Hints

- A TypedDict lists the keys of a JSON object and the type of each value.
- Use NotRequired[...] for optional keys and nest TypedDicts for nested objects.
- Literal['fast', 'safe'] limits a str parameter to those exact values; mypy rejects anything else.

## Explanation

TypedDict keeps the data a plain dict at runtime, which is what json.loads gives you, while mypy checks key names and value types. Literal turns a stringly typed option into a closed set. TypedDict does not validate data at runtime; use a library such as Pydantic when input comes from outside.

## Checklist

- Model a JSON payload with TypedDict and restrict a mode argument with Literal
- The TypedDict lists every key, with NotRequired for optional ones
- mypy rejects a mode outside the Literal values
- The code is split into functions with clear names, and has no leftover debug prints
