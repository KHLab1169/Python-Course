# --- src/evalbench/cache.py ---
class CachedLLM:
    def __init__(self, inner, cache_dir):
        self.inner = inner
        self.model = inner.model

    def complete(self, messages, *, system="", max_tokens=512, temperature=0.0):
        return self.inner.complete(messages, system=system, max_tokens=max_tokens, temperature=temperature)
# --- tests/test_cache.py ---
from evalbench.cache import CachedLLM
