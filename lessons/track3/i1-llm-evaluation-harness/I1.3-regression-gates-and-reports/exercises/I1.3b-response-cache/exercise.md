# Response cache

Cache model responses keyed by a hash of model, prompt and settings so reruns are fast and cheap.

Call the wrapper `CachedLLM(inner, cache_dir)`. Like every client it has a `model` and a `complete(messages, *, system="", max_tokens=512, temperature=0.0)` that returns the reply text.

## Hints

- Write a wrapper class that has the same complete method as every other client, so it can wrap the real model, the fake or even another wrapper.
- Build the key from everything that affects the reply (model, system, messages, max_tokens, temperature) with json.dumps(sort_keys=True), then hash it with SHA-256.
- Store one small JSON file per key. Write to a temporary file and rename it, so an interrupted run never leaves a broken cache entry. Count hits and misses so you can see the savings.

## Explanation

This builds on I1.1b. Evaluation suites rerun the same prompts constantly, so caching cuts both cost and run time, and makes reruns of an unchanged system perfectly repeatable. Caching only makes sense when the request fully determines the answer you want to reuse, which is why temperature is part of the key. The mistake to avoid is a key that leaves out the system prompt or model name: a changed prompt would then silently reuse stale answers.

## Checklist

- Cache model responses keyed by a hash of model, prompt and settings so reruns are fast and cheap
- The key covers model, system, messages, max_tokens and temperature, so changing any of them misses the cache
- A test counts calls to the wrapped client: the second identical call doesn't reach it
- pytest passes on a fresh clone
- The code is split into functions with clear names, and has no leftover debug prints
