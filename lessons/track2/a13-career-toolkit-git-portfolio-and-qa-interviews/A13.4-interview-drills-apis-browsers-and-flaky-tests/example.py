import random

random.seed(7)
latencies = [random.lognormvariate(-0.9, 0.6) for _ in range(200)]   # seconds until the page is ready

fixed_wait = 0.5
flaky = sum(1 for t in latencies if t > fixed_wait)
print(f"sleep(0.5) then click: fails {flaky} of {len(latencies)} runs")

polling_timeout = 5.0
failed = sum(1 for t in latencies if t > polling_timeout)
average_wait = sum(min(t, polling_timeout) for t in latencies) / len(latencies)
print(f"poll every 0.1 s up to 5 s: fails {failed} of {len(latencies)} runs, waits {average_wait:.2f} s on average")
