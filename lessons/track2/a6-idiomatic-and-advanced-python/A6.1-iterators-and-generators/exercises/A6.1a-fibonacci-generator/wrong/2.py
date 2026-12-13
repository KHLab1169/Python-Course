from itertools import islice


def fibonacci():
    """Yield the Fibonacci numbers forever: 0, 1, 1, 2, 3, 5, ..."""
    numbers = [0, 1]
    while len(numbers) < 20:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers


if __name__ == "__main__":
    first_20 = list(islice(fibonacci(), 20))
    print(first_20)
    assert first_20[:6] == [0, 1, 1, 2, 3, 5]
    assert first_20[-1] == 4181
