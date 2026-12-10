users = 200_000
requests_per_user_per_day = 40
peak_factor = 5                      # the busiest minute is about 5x the average
average_rps = users * requests_per_user_per_day / 86_400
peak_rps = average_rps * peak_factor
print(f"average {average_rps:.0f} requests/s, peak about {peak_rps:.0f} requests/s")

one_server_rps = 150                 # measured with a load test
servers = -(-peak_rps // one_server_rps) + 1      # round up, plus one spare
print(f"app servers needed: {servers:.0f}")

db_ms, cache_ms, hit_rate = 40, 1, 0.9
with_cache = hit_rate * cache_ms + (1 - hit_rate) * (cache_ms + db_ms)
print(f"average read: {db_ms} ms without a cache, {with_cache:.1f} ms with a 90% hit rate")
print(f"database load falls to {(1 - hit_rate) * 100:.0f}% of the reads")

row_bytes, rows_per_day = 300, users * 3
print(f"storage: about {row_bytes * rows_per_day * 365 / 1e9:.0f} GB a year")
