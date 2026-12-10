def countdown_words(n):
    while n > 0:
        yield f"{n}..."           # hand back a value and pause here
        n -= 1
    yield "Go!"


print(list(countdown_words(3)))
gen = countdown_words(1)
print(next(gen), next(gen))

squares = (x * x for x in range(5))   # a generator expression
print(sum(squares))

def running_total():
    total = 0
    while True:
        amount = yield total          # send() puts a value here
        total += amount

acc = running_total()
next(acc)                             # run up to the first yield
print(acc.send(5), acc.send(10))