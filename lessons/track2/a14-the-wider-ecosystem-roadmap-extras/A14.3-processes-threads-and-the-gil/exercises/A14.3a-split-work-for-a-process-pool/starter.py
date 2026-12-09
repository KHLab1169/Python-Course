def chunks(items, workers):
    """Split items into at most `workers` contiguous chunks whose sizes differ by at most one."""
    pass


def parallel_sum(numbers, workers, executor):
    """Sum numbers by giving one chunk to each worker through executor.map."""
    pass


if __name__ == "__main__":
    # Imported here: the browser's Python cannot start processes, but your computer can.
    from concurrent.futures import ProcessPoolExecutor

    with ProcessPoolExecutor(max_workers=4) as pool:
        print(parallel_sum(range(1, 1_000_001), 4, pool))
