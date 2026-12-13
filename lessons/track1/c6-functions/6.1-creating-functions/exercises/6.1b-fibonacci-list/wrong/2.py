def fibs(n):
    # Return a list of the first n Fibonacci numbers.
    result = [0, 1]
    while len(result) < n:
        result.append(result[-1] + result[-2])
    return result[:n]


print(fibs(10))
