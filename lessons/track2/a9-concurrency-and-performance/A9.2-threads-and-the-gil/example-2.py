import threading
import time
from concurrent.futures import ThreadPoolExecutor

class Counter:
    def __init__(self):
        self.value = 0
        self.lock = threading.Lock()
    def unsafe_add(self, n):
        for _ in range(n):
            current = self.value
            time.sleep(0)                 # a pause between read and write; real code pauses unpredictably
            self.value = current + 1
    def safe_add(self, n):
        for _ in range(n):
            with self.lock:
                self.value += 1

def run(method, threads=8, n=500):
    c = Counter()
    ts = [threading.Thread(target=getattr(c, method), args=(n,)) for _ in range(threads)]
    for t in ts: t.start()
    for t in ts: t.join()
    return c.value

print("expected:", 8 * 500)
print("unsafe lost some updates:", run("unsafe_add") < 8 * 500)
print("with a lock:", run("safe_add"))

def count_words(text):
    return len(text.split())
with ThreadPoolExecutor(4) as pool:
    print("no sharing at all:", sum(pool.map(count_words, ["a b c", "d e", "f", "g h i j"])))