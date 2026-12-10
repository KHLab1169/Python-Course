from concurrent.futures import ProcessPoolExecutor


def collatz_steps(n):
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps


# The guard is required: worker processes import this file, and without it each
# worker would try to start its own pool.
if __name__ == "__main__":
    numbers = [27, 97, 871, 6171]
    with ProcessPoolExecutor() as pool:
        for n, steps in zip(numbers, pool.map(collatz_steps, numbers)):
            print(f"{n:>5} reaches 1 in {steps} steps")