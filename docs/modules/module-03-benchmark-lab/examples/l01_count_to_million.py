import time

start = time.perf_counter()
for number in range(1_000_000):
    pass
end = time.perf_counter()
seconds = end - start
print(f"Counted to a million in {seconds:.3f} seconds")
