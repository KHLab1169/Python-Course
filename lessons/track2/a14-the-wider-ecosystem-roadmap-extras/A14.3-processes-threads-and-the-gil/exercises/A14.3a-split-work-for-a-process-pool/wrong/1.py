def chunks(items, workers):
    """Split items into at most `workers` contiguous chunks whose sizes differ by at most one."""
    if workers < 1:
        raise ValueError("workers must be at least 1")
    items = list(items)
    n = min(workers, len(items))
    if n == 0:
        return []
    size, extra = divmod(len(items), n)
    out, start = [], 0
    for k in range(n):
        end = start + size + (1 if k >= n - extra else 0)
        out.append(items[start:end])
        start = end
    return out


def parallel_sum(numbers, workers, executor):
    """Sum numbers by giving one chunk to each worker through executor.map."""
    return sum(executor.map(sum, chunks(numbers, workers)))


if __name__ == "__main__":
    # Imported here: the browser's Python cannot start processes, but your computer can.
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=4) as pool:
        print(parallel_sum(range(1, 1_000_001), 4, pool))
