# Examples for A9.3

## Worked example: ProcessPoolExecutor and the main guard

Each worker is a separate Python process with its own interpreter, so CPU-bound work can use several cores. The if __name__ == "__main__" guard is required, because worker processes import the file.

## Example 1: Real parallelism for CPU-bound work

The worker function lives in its own module so the worker processes can import it, and the entry point is guarded. With several cores, the four chunks run at the same time; each process has its own GIL. Only small numbers travel between processes, so pickling costs almost nothing here.

## Example 2: What cannot be pickled, and the cost of tiny tasks

Top-level functions are pickled by name, so workers can import them; a lambda has no importable name and is refused. Large arguments are copied to each worker, which is why process pools work best with small inputs and outputs and plenty of computation in between.
