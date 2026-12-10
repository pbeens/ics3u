import time

limit = 2    # seconds
count = 0
start = time.perf_counter()
while time.perf_counter() - start < limit:
    count += 1
print(f"Counted to {count:,} in {limit} seconds")
