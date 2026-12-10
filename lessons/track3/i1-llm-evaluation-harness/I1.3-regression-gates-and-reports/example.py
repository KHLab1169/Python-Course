import hashlib
import json

def cache_key(model: str, system: str, messages: list[dict], **settings) -> str:
    payload = {"model": model, "system": system, "messages": messages, "settings": settings}
    # sort_keys makes the JSON identical no matter how the dict was built
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(raw.encode()).hexdigest()[:16]

msgs = [{"role": "user", "content": "How long is the return window?"}]
a = cache_key("claude-sonnet-5-5", "Be brief.", msgs, temperature=0.0, max_tokens=300)
b = cache_key("claude-sonnet-5-5", "Be brief.", msgs, max_tokens=300, temperature=0.0)
c = cache_key("claude-sonnet-5-5", "Be brief.", msgs, temperature=0.7, max_tokens=300)
print(a, b, c, sep="\n")
print("same request, same key:", a == b)
print("different temperature, different key:", a != c)