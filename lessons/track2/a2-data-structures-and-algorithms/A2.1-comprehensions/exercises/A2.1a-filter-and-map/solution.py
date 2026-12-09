def squares_comprehension():
    return [n * n for n in range(1, 101) if n % 3 == 0]


def squares_loop():
    result = []
    for n in range(1, 101):
        if n % 3 == 0:
            result.append(n * n)
    return result


if __name__ == "__main__":
    squares = squares_comprehension()
    assert squares == squares_loop()
    print(len(squares), squares[:5], squares[-1])