import hashlib
import json

def cache_key(model, system, messages, **settings):
    payload = {"model": model, "system": system, "messages": messages, "settings": dict(sorted(settings.items()))}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:16]

msgs = [{"role": "user", "content": "How long do I have to return an item?"}]
a = cache_key("model-x", "You are a support bot.", msgs, temperature=0, max_tokens=300)
b = cache_key("model-x", "You are a support bot.", msgs, max_tokens=300, temperature=0)
c = cache_key("model-x", "You are a helpful support bot.", msgs, temperature=0, max_tokens=300)
print("same request, different argument order -> same key:", a == b)
print("system prompt changed -> new key:", a != c)

cache = {}
usage = {"input": 0, "output": 0, "cached": 0}
def call(key, input_tokens, output_tokens):
    if key in cache:
        usage["cached"] += 1
        return cache[key]
    usage["input"] += input_tokens
    usage["output"] += output_tokens
    cache[key] = "answer"
    return cache[key]

for run in range(2):                                   # second run: everything cached
    for i in range(40):
        call(cache_key("model-x", "sys", [{"role": "user", "content": f"q{i}"}]), 900, 150)
price_in, price_out = 3 / 1_000_000, 15 / 1_000_000    # example prices per token
print(f"tokens in/out: {usage['input']:,}/{usage['output']:,}, cached calls: {usage['cached']}, cost: ${usage['input'] * price_in + usage['output'] * price_out:.2f}")