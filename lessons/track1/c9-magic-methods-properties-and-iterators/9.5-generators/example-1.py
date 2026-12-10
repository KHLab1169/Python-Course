def countdown(n):
    print("  (starting)")
    while n > 0:
        yield n
        n -= 1
    print("  (finished)")

gen = countdown(3)
print("created, nothing has run yet")
print(next(gen))
print(list(gen))

log = ["INFO start", "ERROR disk full", "INFO ok", "ERROR timeout", "WARN slow"]

def errors(lines):
    for line in lines:
        if line.startswith("ERROR"):
            yield line

def messages(lines):
    for line in lines:
        yield line.split(" ", 1)[1]

print(list(messages(errors(log))))
print(sum(n * n for n in range(1, 101)))