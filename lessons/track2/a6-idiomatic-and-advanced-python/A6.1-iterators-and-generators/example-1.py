def countdown(n):
    print("  (starting)")
    while n > 0:
        yield n
        print(f"  (resumed after {n})")
        n -= 1
    print("  (finished)")

gen = countdown(3)
print("created, nothing has run yet:", type(gen).__name__)
print(next(gen))
print(next(gen))
print(list(gen))
print(next(gen, "exhausted"))