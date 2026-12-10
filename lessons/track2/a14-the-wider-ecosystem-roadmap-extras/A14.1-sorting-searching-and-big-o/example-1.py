import time

emails = [f"user{i}@example.com" for i in range(20_000)]
emails += emails[:5_000]          # 5,000 duplicates at the end

start = time.perf_counter()
seen_list, dupes_slow = [], 0
for e in emails:
    if e in seen_list:            # scans the whole list every time: O(n) inside a loop
        dupes_slow += 1
    else:
        seen_list.append(e)
slow = time.perf_counter() - start

start = time.perf_counter()
seen_set, dupes_fast = set(), 0
for e in emails:
    if e in seen_set:             # hash lookup: O(1) on average
        dupes_fast += 1
    else:
        seen_set.add(e)
fast = time.perf_counter() - start

print("duplicates:", dupes_slow, dupes_fast)
ratio = slow / fast
print(f"list version is about {ratio:,.0f} times slower" if ratio > 20 else "the set version is much faster")