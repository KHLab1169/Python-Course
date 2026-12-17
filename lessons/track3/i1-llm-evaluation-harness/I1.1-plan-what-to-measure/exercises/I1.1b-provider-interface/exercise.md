# Provider interface

Define an LLMClient Protocol with a scripted FakeLLM for tests and an adapter for one real provider, chosen by an environment variable.

Every client has `complete(messages, *, system="", max_tokens=512, temperature=0.0)`, which returns the reply text. `FakeLLM(script=[...])` gives its replies in order, and `FakeLLM(responder=f)` answers with `f(system, last_message)`, which may raise an error. `get_client()` reads `EVALBENCH_PROVIDER`: `fake` gives a `FakeLLM`, and an unknown name raises `ValueError`.

## Hints

- Define a Protocol with a model attribute and one complete(messages, *, system, max_tokens, temperature) method that returns text. Everything else in the harness talks only to this interface.
- The fake needs to cover three test styles: a fixed script of replies in order, a responder function for smarter behaviour, and regex rules. Record every call so tests can check what was sent.
- Import the provider SDK inside the adapter's __init__, not at the top of the module, so nothing breaks when the SDK is missing. Choose the client with an environment variable, defaulting to the fake.

## Explanation

Hiding providers behind one Protocol is what makes the harness testable and cheap: every test uses FakeLLM, and switching to a real model is one environment variable (EVALBENCH_PROVIDER=anthropic plus ANTHROPIC_API_KEY). The adapter test replaces the SDK with a stub to check the argument mapping without a network call. Importing the SDK at module level is the usual mistake; it forces every user and CI job to install it.

## Checklist

- Define an LLMClient Protocol with a scripted FakeLLM for tests and an adapter for one real provider, chosen by an environment variable
- FakeLLM covers a fixed script, a function of the prompt, and an error, with no network
- Switching to the real provider takes one environment variable and no other code change
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
