class InlinePool:
    """Runs jobs one by one in this process, with the same map interface as real pools."""
    def __init__(self):
        self.jobs = 0
    def map(self, fn, iterable):
        results = []
        for item in iterable:
            self.jobs += 1
            results.append(fn(item))
        return results

def word_counts(texts, pool):
    return sum(pool.map(lambda t: len(t.split()), texts))

pool = InlinePool()
print(word_counts(["the quick brown fox", "jumps over", "the lazy dog"], pool), "words in", pool.jobs, "jobs")